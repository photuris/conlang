"""Word-by-word glosses from the lexicon."""

from functools import cache

from conlang.vocabulary import LEXICON
from conlang.words import Word, read, skeleton

LENS = {
    "a": "",
    "e": "by-origin",
    "i": "by-form",
    "o": "by-substance",
    "u": "by-function",
}
ROLE = {"a": "IS/DOES", "e": "DOER", "i": "-ly", "o": "TARGET", "u": "GOAL"}
LINK = {"a": "&", "e": "from", "i": "like", "o": "of", "u": "for"}
SOURCE = {
    "a": "undisclosed",
    "e": "told",
    "i": "felt",
    "o": "perceived",
    "u": "reasoned",
}
PARTICLES = {
    **{f"{v}r": f"CLAIM:{name}" for v, name in SOURCE.items()},
    **{f"{v}s": f"ASK:{name}" for v, name in SOURCE.items()},
    "as": "ASK",
    "am": "DECLARE",
    "em": "REQUIRED",
    "im": "IMAGINE",
    "om": "WISH",
    "um": "PLEASE",
    "al": "every",
    "el": "some-amount",
    "il": "one-may-vary",
    "ol": "one-certain",
    "ul": "this",
    "an": "if",
    "en": "because",
    "in": "which",
    "on": "that",
    "un": "so-that",
    "ax": "and",
    "ex": "or",
    "ix": "namely",
    "ox": "per",
    "ux": "CLOSE",
    "ak": "not",
    "ek": "no-longer",
    "ik": "only-seemingly",
    "ok": "(unused)",
    "uk": "not-yet",
}
PERSON = {"w": "I/we", "y": "you", "h": "TOPIC", "x": "what"}


@cache
def roots() -> dict[str, str]:
    """Consonant skeleton to short meaning."""
    lines = (LEXICON / "roots.tsv").read_text().splitlines()[1:]

    return {
        skeleton(root): meaning.split(",")[0]
        for root, meaning, *_ in (line.split("\t") for line in lines)
    }


def gloss_root(root: str) -> str:
    meaning = roots().get(skeleton(root))
    if meaning is None:
        raise ValueError(f"no such root: {root}")
    lens = LENS[root[1]]

    return f"{meaning}({lens})" if lens else meaning


def gloss_word(word: Word) -> str:
    if word.kind == "particle":
        return PARTICLES[word.text]
    if word.kind == "name":
        return word.text
    if word.kind == "pronoun":
        return f"{PERSON[word.text[0]]}.{ROLE[word.ending]}"
    head, *rest = reversed(word.roots)
    joined = "".join(f"-{LINK[p[-1]]}-{gloss_root(p)}" for p in rest)

    return f"{gloss_root(head)}{joined}.{ROLE[word.ending]}"


def gloss(text: str) -> str:
    return " ".join(gloss_word(w) for w in read(text))
