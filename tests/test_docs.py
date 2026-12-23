"""Every example in the documents must be correct."""

import re
from pathlib import Path

import pytest

from conlang.gloss import gloss
from conlang.grammar import parses, problems

DOCS = Path(__file__).parents[1] / "docs"
OPENER = r"(?:[aeiu]k )*[aeiou][rsm]\b"
QUOTED = re.compile(rf"`({OPENER}[^`]* [^`]*)`")
FENCED = re.compile(rf"^((?:{OPENER}[^.?!]*[.?!] ?)+)", re.MULTILINE)
SKIP = re.compile(r"\bP\b|…")


def is_sentence(text: str) -> bool:
    """Skip patterns such as `em ak P` and bare openers such as `ak or`."""
    words = re.findall(r"[A-Za-z]+", text)

    return not SKIP.search(text) and any(w[0] not in "aeiou" for w in words)


def examples() -> list[str]:
    found = []
    for path in sorted(DOCS.glob("*.md")):
        text = path.read_text()
        for pattern in (QUOTED, FENCED):
            for example in pattern.findall(text):
                found += re.findall(r"[^\s.?!][^.?!]*[.?!]?", example)

    return [s for s in found if is_sentence(s)]


@pytest.mark.parametrize("sentence", examples())
def test_example_is_correct(sentence: str) -> None:
    trees = parses(sentence)
    assert len(trees) == 1
    assert problems(trees[0]) == []
    assert gloss(sentence)
