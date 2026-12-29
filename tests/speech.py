"""Build random grammatical text from the grammar's own shapes."""

import random

from conlang.words import MEDIALS, ONSETS, PRONOUNS, VOWELS

CLAUSE_OPENERS = ("an", "en", "on", "un")


class Speaker:
    def __init__(self, seed: int) -> None:
        self.rng = random.Random(seed)

    def chance(self, p: float) -> bool:
        return self.rng.random() < p

    def pick(self, options: str | list[str] | tuple[str, ...]) -> str:
        return self.rng.choice(options)

    def denial(self) -> str:
        return self.pick("aeiu") + "k"

    def word(self, role: str) -> str:
        def root(last: str) -> str:
            return (
                self.pick(ONSETS)
                + self.pick(VOWELS)
                + self.pick(MEDIALS)
                + last
            )

        if self.chance(0.15):
            return root(self.pick(VOWELS)) + "n" + root(role)

        return root(role)

    def quality(self) -> list[str]:
        if self.chance(0.2):
            return [self.pick(PRONOUNS) + "i"]
        if self.chance(0.1):
            link = self.pick(("ax", "ex"))
            return [self.word("i"), link, self.word("i")]

        return [self.word("i")]

    def which(self) -> list[str]:
        which = self.pick(("al", "il", "ol", "ul", "el"))
        amount = ["el"] if which != "el" and self.chance(0.2) else []

        return [which, *amount]

    def noun(self, role: str, depth: int) -> list[str]:
        if self.chance(0.25):
            name = ["Astra"] if self.chance(0.3) else []
            return [self.pick(PRONOUNS) + role, *name]
        out = self.which() if self.chance(0.4) else []
        if self.chance(0.3):
            out += self.quality()
        out.append(self.word(role))
        if self.chance(0.15):
            out += ["ox", self.word(self.pick("eiou"))]
        if depth and self.chance(0.15):
            out += ["in", *self.sourced(depth - 1), "ux"]
        if self.chance(0.05):
            out += ["ix", *self.noun(role, 0)]

        return out

    def phrase(self, depth: int) -> list[str]:
        role = self.pick("eou")
        out = self.noun(role, depth)
        if self.chance(0.15):
            out += [self.pick(("ax", "ex")), *self.noun(role, depth)]

        return out

    def predicate(self) -> list[str]:
        out = self.quality() if self.chance(0.2) else []

        return [*out, self.word("a")]

    def clause(self, depth: int) -> list[str]:
        items = [self.phrase(depth) for _ in range(self.rng.randint(0, 3))]
        items.append(self.predicate())
        if self.chance(0.15):
            which = self.which() if self.chance(0.3) else []
            items.append([*which, *self.quality(), "ux"])
        if depth and self.chance(0.25):
            opener = self.pick(CLAUSE_OPENERS)
            items.append([opener, *self.sourced(depth - 1), "ux"])
        self.rng.shuffle(items)
        if self.chance(0.25):
            where = self.rng.randrange(len(items))
            items[where] = [self.denial(), *items[where]]

        return [w for item in items for w in item]

    def source(self) -> list[str]:
        out = [self.denial()] if self.chance(0.1) else []
        out.append(self.pick(VOWELS) + self.pick("rsm"))
        if self.chance(0.1):
            out += ["ax", self.pick(VOWELS) + self.pick("rsm")]

        return out

    def sourced(self, depth: int) -> list[str]:
        start = self.source() if self.chance(0.3) else []

        return start + self.clause(depth)

    def sentence(self) -> list[str]:
        out = self.source() + self.clause(2)
        while out[-1] == "ux" and self.closes_clause(out):
            out.pop()

        return out

    def reply(self) -> list[str]:
        """A sentence with no -a word outside its inner clauses."""
        out = self.source()
        if self.chance(0.2):
            out.append(self.denial())
        for _ in range(self.rng.randint(1, 2)):
            if self.chance(0.7):
                out += self.phrase(1)
            elif self.chance(0.5):
                out += [*self.quality(), "ux"]
            else:
                out += [self.pick(CLAUSE_OPENERS), *self.sourced(0), "ux"]

        return out

    def closes_clause(self, words: list[str]) -> bool:
        """A final ux may be dropped unless it closes a setting."""
        return words[-2][-1] != "i" and self.chance(0.5)

    def text(self) -> list[str]:
        return [
            w for _ in range(self.rng.randint(1, 3)) for w in self.sentence()
        ]
