"""Split a stream of letters into words. Needs no dictionary."""

import re
from dataclasses import dataclass
from functools import cache

ONSETS = "ptkmnslrf"
PRONOUNS = "wyhx"
VOWELS = "aeiou"
CODAS = "rsmlnxk"
CLUSTERS = (
    "mp nt nk ns ny lp lt lk lm ls ly rp rt rk rm rn rs ry sp st sk kw".split()
)
MEDIALS = [*"ptkmnslrfhwyx", *CLUSTERS]
SEAM = "n"

_MEDIAL = "|".join(sorted(MEDIALS, key=len, reverse=True))
ROOT = f"[{ONSETS}][{VOWELS}](?:{_MEDIAL})[{VOWELS}]"
_ROOT = re.compile(ROOT)
_WORD = re.compile(f"{ROOT}(?:{SEAM}{ROOT})*")
_PARTICLE = re.compile(f"[{VOWELS}][{CODAS}]")
_PRONOUN = re.compile(f"[{PRONOUNS}][{VOWELS}]")
_NAME = re.compile(r"[A-Z][A-Za-z]*")


@dataclass(frozen=True)
class Word:
    text: str
    kind: str

    @property
    def ending(self) -> str:
        return self.text[-1]

    @property
    def roots(self) -> list[str]:
        """The roots of a content word, each as spoken."""
        parts, rest = [], self.text
        while rest:
            found = _ROOT.match(rest)
            if not found:
                raise ValueError(f"bad word shape: {self.text}")
            parts.append(found.group())
            rest = rest[found.end() :].removeprefix(SEAM)

        return parts


def classify(text: str) -> Word:
    for kind, pattern in (
        ("name", _NAME),
        ("pronoun", _PRONOUN),
        ("particle", _PARTICLE),
        ("word", _WORD),
    ):
        if pattern.fullmatch(text):
            return Word(text, kind)

    raise ValueError(f"not a possible word: {text!r}")


def read(sentence: str) -> list[Word]:
    """Read ordinary spaced text."""
    return [classify(w) for w in re.findall(r"[A-Za-z]+", sentence)]


def splits(stream: str) -> list[list[str]]:
    """Every way to cut unspaced lowercase letters into words."""

    @cache
    def after(start: int) -> list[list[str]]:
        if start == len(stream):
            return [[]]
        found = []
        for end in range(start + 2, len(stream) + 1):
            piece = stream[start:end]
            if any(p.fullmatch(piece) for p in (_PRONOUN, _PARTICLE, _WORD)):
                found += [[piece, *rest] for rest in after(end)]

        return found

    return after(0)


def skeleton(root: str) -> str:
    """Drop the lens and role vowels: tala, tule and toli are all t-l."""
    return f"{root[0]}-{root[2:-1]}"
