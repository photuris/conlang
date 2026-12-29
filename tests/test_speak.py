"""Where the stress falls."""

from itertools import pairwise

import pytest
from test_docs import examples

from conlang.speak import phonemes, stresses
from conlang.words import VOWELS, read


@pytest.mark.parametrize(
    ("sentence", "spoken", "sung"),
    [
        ("ur wi ranko yi runka", "rank'o ji runk'a", "r'anko ji r'unka"),
        ("ar parnunkarye sanya", "parnunkarj'e", "parnunk'arje"),
        ("or ha", "or h'a", "or h'a"),
        ("ur ak ha", "ur ak h'a", "ur ak h'a"),
        ("os xa ho", "os S'a ho", "os S'a ho"),
        ("or marko xa", "mark'o Sa", "m'arko Sa"),
        ("or ha ax ha", "or h'a aS h'a", "or h'a aS h'a"),
        ("os xo", "os S'o", "os S'o"),
        ("os xe xo", "os Se S'o", "os Se S'o"),
        ("os en xa", "os en S'a", "os en S'a"),
        ("or he Astra marka", "astr'a mark'a", "astr'a m'arka"),
    ],
)
def test_stress(sentence: str, spoken: str, sung: str) -> None:
    assert spoken in phonemes(read(sentence))
    assert sung in phonemes(read(sentence), sung=True)


def test_name_without_a_vowel_is_refused() -> None:
    with pytest.raises(ValueError, match="Sky"):
        stresses(read("or he Sky ha"))


@pytest.mark.parametrize("sung", [False, True])
@pytest.mark.parametrize("sentence", examples())
def test_every_sentence_has_a_beat_and_beats_never_meet(
    sentence: str, sung: bool
) -> None:
    words = read(sentence)
    beats = [
        i == stressed
        for word, stressed in zip(
            words, stresses(words, sung=sung), strict=True
        )
        for i, c in enumerate(word.text.lower())
        if c in VOWELS
    ]
    assert any(beats)
    assert not any(a and b for a, b in pairwise(beats))
