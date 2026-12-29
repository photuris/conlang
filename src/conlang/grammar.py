"""Return every parse of a text, so ambiguity is visible, not hidden."""

from __future__ import annotations

import itertools
import re
from collections.abc import Callable, Iterator
from functools import wraps

from conlang.words import Word, read

type Tree = tuple[str, list[Tree | Word]]
type Parts = list[Tree | Word]
type Found = list[tuple[list[Tree | Word], int]]
type Rule = Callable[[Parser, int], Found]

ROLES = "eou"
DENIALS = ("ak", "ek", "ik", "uk")
WHICH = ("al", "il", "ol", "ul")
SETTINGS = ("setting", "doubted")


def node(name: str) -> Callable[[Rule], Rule]:
    """Cache a rule and wrap what it finds in a named tree node."""

    def wrap(rule: Rule) -> Rule:
        @wraps(rule)
        def cached(self: Parser, i: int) -> Found:
            key = (name, i)
            if key not in self.cache:
                self.cache[key] = [
                    ([(name, parts)], j) for parts, j in rule(self, i)
                ]

            return self.cache[key]

        return cached

    return wrap


def then(first: Found, rule: Callable[[int], Found]) -> Found:
    return [(left + right, k) for left, j in first for right, k in rule(j)]


def maybe(first: Found, rule: Callable[[int], Found]) -> Found:
    return first + then(first, rule)


def many(first: Found, rule: Callable[[int], Found]) -> Found:
    """The first part, then zero or more of the rule."""
    result, last = list(first), first
    while last:
        last = then(last, rule)
        result += last

    return result


class Parser:
    def __init__(self, words: list[Word]) -> None:
        self.words = words
        self.cache: dict[tuple[str, int], Found] = {}

    def word(self, i: int, test: Callable[[Word], bool]) -> Found:
        if i < len(self.words) and test(self.words[i]):
            return [([self.words[i]], i + 1)]

        return []

    def particle(self, i: int, *texts: str) -> Found:
        return self.word(i, lambda w: w.text in texts)

    def coda(self, i: int, codas: str) -> Found:
        return self.word(
            i, lambda w: w.kind == "particle" and w.ending in codas
        )

    def content(self, i: int, endings: str) -> Found:
        return self.word(i, lambda w: w.kind == "word" and w.ending in endings)

    def pronoun(self, i: int, endings: str) -> Found:
        bare = self.word(
            i, lambda w: w.kind == "pronoun" and w.ending in endings
        )

        return maybe(bare, lambda j: self.word(j, lambda w: w.kind == "name"))

    def ends_sentence(self, i: int) -> bool:
        while i < len(self.words) and self.words[i].text in DENIALS:
            i += 1

        return i == len(self.words) or (
            self.words[i].kind == "particle" and self.words[i].ending in "rsm"
        )

    def close(self, i: int) -> Found:
        found = self.particle(i, "ux")

        return found or ([([], i)] if self.ends_sentence(i) else [])

    def unit(self, i: int) -> Found:
        return self.content(i, "i") + self.pronoun(i, "i")

    @node("quality")
    def quality(self, i: int) -> Found:
        return self.linked(self.unit, i)

    def qualities(self, i: int) -> Found:
        return many([([], i)], self.quality)

    def pick(self, i: int) -> Found:
        """Which one, how much, or both: il el, some amount for each."""
        which = self.particle(i, *WHICH)

        return maybe(which, self.amount) + self.amount(i)

    def amount(self, i: int) -> Found:
        return self.particle(i, "el")

    @node("setting")
    def setting(self, i: int) -> Found:
        start = maybe([([], i)], self.pick)

        return then(
            then(then(start, self.quality), self.qualities),
            lambda j: self.particle(j, "ux"),
        )

    @node("per")
    def per(self, i: int) -> Found:
        return then(
            self.particle(i, "ox"),
            lambda j: self.content(j, "eiou") + self.pronoun(j, ROLES),
        )

    @node("which")
    def relative(self, i: int) -> Found:
        body = then(self.particle(i, "in"), self.sourced)

        return then(body, self.close)

    @node("namely")
    def namely(self, i: int) -> Found:
        return then(self.particle(i, "ix"), self.simple)

    @node("noun")
    def simple(self, i: int) -> Found:
        start = maybe([([], i)], self.pick)
        named = then(
            then(start, self.qualities),
            lambda j: self.content(j, ROLES) + self.pronoun(j, ROLES),
        )
        varied = many(named, self.per)
        related = maybe(varied, self.relative)

        return related + [
            (parts, j)
            for parts, j in then(related, self.namely)
            if role(("noun", parts)) == role(parts[-1][1][1])
        ]

    def linked(self, part: Callable[[int], Found], i: int) -> Found:
        """One part, or several joined by the same link word."""
        found = part(i)
        for link in ("ax", "ex"):
            joined = then(part(i), lambda j, x=link: self.particle(j, x))
            found = found + many(
                then(joined, part),
                lambda j, x=link: then(self.particle(j, x), part),
            )

        return found

    @node("phrase")
    def phrase(self, i: int) -> Found:
        return [
            (parts, j)
            for parts, j in self.linked(self.simple, i)
            if len({role(p) for p in parts if is_tree(p)}) == 1
        ]

    @node("does")
    def one_predicate(self, i: int) -> Found:
        return then(
            self.qualities(i),
            lambda j: self.content(j, "a") + self.pronoun(j, "a"),
        )

    @node("predicate")
    def predicate(self, i: int) -> Found:
        return self.linked(self.one_predicate, i)

    @node("subclause")
    def subclause(self, i: int) -> Found:
        body = then(self.particle(i, "an", "en", "on", "un"), self.sourced)

        return then(body, self.close)

    def piece(self, i: int) -> Found:
        """Any part of a sentence but its -a word."""
        return self.phrase(i) + self.setting(i) + self.subclause(i)

    def item(self, i: int) -> Found:
        body = self.piece(i) + self.predicate(i)

        return body + then(self.particle(i, *DENIALS), self.item)

    @node("clause")
    def clause(self, i: int) -> Found:
        return [
            (parts, j)
            for parts, j in many(self.item(i), self.item)
            if sum(map(is_predicate, parts)) == 1
        ]

    @node("reply")
    def reply(self, i: int) -> Found:
        """Pieces with no -a word. A denial can only come first."""
        return many(then(self.denials(i), self.piece), self.piece)

    @node("opener")
    def opener(self, i: int) -> Found:
        one = self.coda(i, "rsm")
        linked = then(one, lambda j: self.particle(j, "ax"))

        return one + then(linked, self.opener)

    def denials(self, i: int) -> Found:
        return many([([], i)], lambda j: self.particle(j, *DENIALS))

    def source(self, i: int) -> Found:
        return then(self.denials(i), self.opener)

    def sourced(self, i: int) -> Found:
        """A clause inside a sentence, which may name its own source."""
        return self.clause(i) + then(self.source(i), self.clause)

    @node("sentence")
    def sentence(self, i: int) -> Found:
        return then(self.source(i), self.clause)

    @node("short")
    def short(self, i: int) -> Found:
        """A sentence without its -a word, which has to be borrowed."""
        return then(self.source(i), self.reply)

    def text(self) -> Iterator[Tree]:
        """Full sentences run together, or one short reply by itself."""
        for parts, j in many(self.sentence(0), self.sentence) + self.short(0):
            if j == len(self.words):
                yield ("text", parts)


def is_tree(part: Tree | Word) -> bool:
    return isinstance(part, tuple)


def role(noun: Tree) -> str:
    """The role vowel of a noun phrase."""
    return heads(noun)[0][-1]


def walk(tree: Tree) -> Iterator[Tree]:
    yield tree
    for part in tree[1]:
        if is_tree(part):
            yield from walk(part)


def picked(noun: Tree) -> bool:
    """Has a pick, a pronoun, or a quality with a pronoun in it."""
    own = [w for w in noun[1] if isinstance(w, Word)]
    for part in noun[1]:
        if is_tree(part) and part[0] == "quality":
            own += [w for w in part[1] if isinstance(w, Word)]

    return any(w.text in WHICH or w.kind == "pronoun" for w in own)


def problems(text: Tree) -> list[str]:
    """Hidden choices, with each short reply read in full."""
    found: list[str] = []
    said: Parts = []
    before: Parts = []
    for name, (*opening, (_, items)) in text[1]:
        borrows = name == "short" or is_answer(items)
        pieces = [p for p in items if not is_predicate(p)]
        refused = denies(opening) or denies(pieces)
        asked = opening[-1][1][0].ending == "s"
        whole = complete(said, pieces) if borrows else items
        old = clause_problems(said) if borrows else []
        found += unplaced(said, pieces) if borrows else []
        found += [p for p in clause_problems(whole) if p not in old]
        found += [p for item in items for p in inner_problems(item)]
        if not borrows:
            said = before = whole
        elif not refused:
            said, before = whole, said if asked else whole
        else:
            said = take_back(said, before, pieces)

    return found


def denies(parts: Parts) -> bool:
    """Two denials cancel out: ak uk is already, and ak ek is still."""
    return sum(isinstance(p, Word) for p in parts) % 2 == 1


def take_back(said: Parts, before: Parts, refused: Parts) -> Parts:
    """Drop what a question brought in, or only the pieces refused."""
    slots = {slot(p) for p in refused} - {""}
    kept = [p for p in said if slot(p) not in {*slots, ""} and p not in before]

    return complete(before, kept) if slots else before


def inner_problems(item: Tree | Word) -> list[str]:
    if not is_tree(item):
        return []

    return [
        problem
        for name, parts in walk(item)
        if name == "clause"
        for problem in clause_problems(parts)
    ]


def complete(said: Parts, reply: Parts) -> Parts:
    """Put each piece in place of its like, or in front if it has none."""
    news = any(
        slot(p) == "ux" and not asks(p) and p not in said for p in reply
    )
    whole = [loosen(p) if news else p for p in said]
    added = []
    for piece in reply:
        alike = [i for i, p in enumerate(said) if replaces(piece, p)]
        rivals = [p for p in reply if slot(p) == slot(piece)]
        if slot(piece) and piece in said:
            whole[said.index(piece)] = piece
        elif len(alike) == len(rivals) == 1:
            whole[alike[0]] = piece
        else:
            added.append(piece)

    return added + whole


def loosen(part: Tree | Word) -> Tree | Word:
    """Doubt an al setting once a new one arrives.

    People can tell a time from a place. This check cannot, so it lets no
    ox rely on the old setting, and still asks for ol or il.
    """
    if slot(part) == "ux" and starts_with(part, "al"):
        return ("doubted", part[1])

    return part


def slot(part: Tree | Word) -> str:
    """The kind of piece: its ending, its opening word or ux."""
    if not is_tree(part) or is_predicate(part):
        return ""
    if part[0] == "phrase":
        return f"-{role(part[1][0])}"

    return "ux" if part[0] in SETTINGS else part[1][0].text


def replaces(piece: Tree | Word, old: Tree | Word) -> bool:
    """A setting only fills an open question or repeats itself here."""
    if not slot(piece) or slot(piece) != slot(old):
        return False

    return slot(piece) != "ux" or asks(old) or piece == old


def asks(setting: Tree) -> bool:
    return any(
        isinstance(p, Word) and p.kind == "pronoun" and p.text[0] == "x"
        for _, parts in walk(setting)
        for p in parts
    )


def unplaced(said: Parts, reply: Parts) -> list[str]:
    """Pieces that could go in more than one place."""
    found = []
    for name in dict.fromkeys(slot(p) for p in reply if slot(p)):
        old, new = ([p for p in ps if slot(p) == name] for ps in (said, reply))
        if name != "ux" and old and len(old + new) > 2:
            found.append(f"{name}: two of these, so say the whole sentence")
    return found


def is_predicate(part: Tree | Word) -> bool:
    return is_tree(part) and part[0] == "predicate"


def is_answer(items: Parts) -> bool:
    """Is the only -a word ha, which stands for what was asked?"""
    words = [
        does[1][-1].text
        for predicate in filter(is_predicate, items)
        for does in filter(is_tree, predicate[1])
    ]

    return words == ["ha"]


def clause_problems(parts: list[Tree | Word]) -> list[str]:
    found = []
    every_noun = [n for stretch in stretches(parts) for n in stretch]
    for stretch in stretches(parts):
        ranged = [
            word
            for n in stretch
            if starts_with(n, "al") and n[0] != "doubted"
            for word in heads(n)
        ]
        for noun in stretch:
            for key in keys(noun):
                if ranged.count(key) != 1:
                    found.append(
                        f"ox {key}: must match exactly one al word"
                        " in this stretch"
                    )
                if not starts_with(noun, "il"):
                    found.append(f"ox {key}: only an il noun can vary")
    if any(starts_with(n, "al") for n in every_noun):
        found += [
            f"{heads(n)[0]}: say ol or il, this clause has al"
            for n in every_noun
            if n[0] == "noun" and not picked(n)
        ]

    return found


def stretches(parts: list[Tree | Word]) -> list[list[Tree]]:
    """Nouns and settings, cut wherever a denial starts a new scope."""
    found: list[list[Tree]] = [[]]
    for part in parts:
        if is_tree(part):
            found[-1] += own_nouns(part)
        else:
            found.append([])

    return found


def own_nouns(item: Tree) -> list[Tree]:
    """Nouns and settings of this clause, not of clauses inside it."""
    if item[0] in SETTINGS:
        return [item]
    if item[0] not in ("phrase", "namely"):
        return []
    nouns = [p for p in item[1] if is_tree(p)]
    also = [
        inner
        for noun in nouns
        for p in noun[1]
        if is_tree(p) and p[0] == "namely"
        for inner in own_nouns(p)
    ]

    return nouns + also


def starts_with(noun: Tree, text: str) -> bool:
    first = noun[1][0]

    return isinstance(first, Word) and first.text == text


def heads(noun: Tree) -> list[str]:
    """The head word, or every linked word of a setting's last quality."""
    words = [w for w in noun[1] if isinstance(w, Word)]
    if noun[0] in SETTINGS:
        quality = [p for p in noun[1] if is_tree(p)][-1]
        words = [w for w in quality[1] if isinstance(w, Word)]

    return [w.text for w in words if w.kind in ("word", "pronoun")]


def keys(noun: Tree) -> list[str]:
    return [p[1][1].text for p in noun[1] if is_tree(p) and p[0] == "per"]


def parses(text: str) -> list[Tree]:
    """Every parse. A full stop, ? or ! must end each sentence."""
    segments = [t for t in re.split(r"[.?!]", text) if t.strip()]
    choices = [
        [t[1] for t in Parser(read(s)).text() if len(t[1]) == 1]
        for s in segments
    ]

    return [
        ("text", [tree for parts in combination for tree in parts])
        for combination in itertools.product(*choices)
        if combination
    ]


def show(tree: Tree, depth: int = 0) -> str:
    name, parts = tree
    lines = ["  " * depth + name]
    for part in parts:
        if isinstance(part, Word):
            lines.append("  " * (depth + 1) + part.text)
        else:
            lines.append(show(part, depth + 1))

    return "\n".join(lines)
