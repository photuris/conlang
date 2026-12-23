"""The language's structural promises."""

import pytest
from speech import Speaker

from conlang.grammar import Parser, parses, problems
from conlang.vocabulary import LEXICON, distance, read_fields
from conlang.words import classify, read, splits

SPEECHES = 400


@pytest.mark.parametrize("seed", range(SPEECHES))
def test_text_has_one_split_and_one_parse(seed: int) -> None:
    words = Speaker(seed).text()
    unnamed = [w for w in words if w[0].islower()]
    assert splits("".join(unnamed)) == [unnamed]
    assert len(list(Parser(read(" ".join(words))).text())) == 1


@pytest.mark.parametrize(
    ("sentence", "complaint"),
    [
        ("ar al parne karyo sanya", "say ol or il"),
        ("ar al parne el karyo sanya", "say ol or il"),
        ("ar al parne al rafu il karyo ox parni farma", "exactly one"),
        ("ar il karyo ox parne ak al parne sanya", "in this stretch"),
        ("ar al parne ix il narye ox karyo sanya", "exactly one"),
        ("ar al parne ol karyo ix marko parta", "say ol or il"),
        ("ar al kani ux al parne ol karyo ox parne nara", "only an il"),
    ],
)
def test_hidden_choice_is_reported(sentence: str, complaint: str) -> None:
    (tree,) = parses(sentence)
    assert any(complaint in p for p in problems(tree))


@pytest.mark.parametrize(
    "sentence",
    [
        "ar al parne mawi ax wi karyo nara",
        "ar al rati ax kani ux al parne il karyo ox kani nara",
        "ar al parne hi karyo sanya",
    ],
)
def test_open_choice_is_accepted(sentence: str) -> None:
    (tree,) = parses(sentence)
    assert problems(tree) == []


@pytest.mark.parametrize(
    "sentence",
    [
        "or ok mafa",
        "ok or mafa",
        "or we. marko parta.",
        "or mafa or we parta",
        "or mawi ax rawi ex sarsi marko parta",
        "we marko parta",
        "or we parta marko sanya",
        "or we marko parta ak",
        "or marko ax rafe parta",
        "or marko ix rafe parta",
        "or marko pakwa rati",
    ],
)
def test_broken_sentence_has_no_parse(sentence: str) -> None:
    assert parses(sentence) == []


@pytest.mark.parametrize("text", ["ve", "marko1", "strako", "oz", "ta"])
def test_impossible_word_is_refused(text: str) -> None:
    with pytest.raises(ValueError, match="not a possible word"):
        classify(text)


def test_roots_are_distinct_and_unlike_their_neighbours() -> None:
    fields = read_fields()
    rows = (LEXICON / "roots.tsv").read_text().splitlines()[1:]
    roots = {r.split("\t")[1]: r.split("\t")[0] for r in rows}
    shape = {m: (r[0], r[2:-1]) for m, r in roots.items()}
    assert roots.keys() == fields.keys()
    assert len(set(shape.values())) == len(shape)
    for a in shape:
        for b in shape:
            if a < b and fields[a] == fields[b]:
                assert distance(shape[a], shape[b]) > 0.5
