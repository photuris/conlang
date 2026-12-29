"""The language's structural promises."""

import pytest
from speech import Speaker

from conlang.grammar import Parser, complete, parses, problems
from conlang.vocabulary import LEXICON, distance, read_fields
from conlang.words import Word, classify, read, splits

SPEECHES = 400


@pytest.mark.parametrize("seed", range(SPEECHES))
def test_text_has_one_split_and_one_parse(seed: int) -> None:
    words = Speaker(seed).text()
    unnamed = [w for w in words if w[0].islower()]
    assert splits("".join(unnamed)) == [unnamed]
    assert len(list(Parser(read(" ".join(words))).text())) == 1


@pytest.mark.parametrize("seed", range(SPEECHES))
def test_short_reply_has_one_split_and_one_parse(seed: int) -> None:
    words = Speaker(seed).reply()
    unnamed = [w for w in words if w[0].islower()]
    assert splits("".join(unnamed)) == [unnamed]
    (tree,) = parses(" ".join(words))
    assert [name for name, _ in tree[1]] == ["short"]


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
        ("ar al parne il karyo nara. ar karyo.", "say ol or il"),
        ("ar xe karyo nara? ar al parne.", "say ol or il"),
        ("ar al parne il karyo nara. ar ha. ar karyo.", "say ol or il"),
        ("ar rafe karyo nara. as ol karyo? ar ak ha. ar al parne.", "say ol"),
        (
            "or we al kani ux il karyo ox kani nara. or al rati ux.",
            "must match exactly one",
        ),
        ("or parne marko rakwo parta. or fasko.", "say the whole sentence"),
        (
            "ar al kani ux paxi ux il karyo ox kani nara. ar al rati ux.",
            "must match exactly one",
        ),
        ("ar xi tampi ux we karyo nara? ar al kani ux.", "say ol or il"),
        ("ar al kani ux we ol karyo nara. ar rati ux. ar laro.", "say ol"),
        (
            "ar al parne ak il karyo nara. as al rafe? ar ak al rafe."
            " ar il karyo ox parne.",
            "exactly one",
        ),
        (
            "ar we al kani ux il karyo nara. as xi ux? ar rati ux."
            " ar il karyo ox kani.",
            "exactly one",
        ),
        ("ar we al kani ux ol karyo nara. as xi paxi ux? ar laro.", "say ol"),
        ("ar xe karyo nara? ar al parne ha.", "say ol or il"),
        ("ar rafe karyo nara. as ol karyo? ak ar ha. ar al parne.", "say ol"),
        (
            "ar rafe karyo nara. as ol karyo? ar ak ol karyo. ar al parne.",
            "say ol or il",
        ),
        (
            "ar rafe ol karyo nara. as lalo? or ak uk ha. ar al parne.",
            "say ol",
        ),
        (
            "ar we al kani ux il karyo ox kani nara. as xi ux? ar rati ux.",
            "must match exactly one",
        ),
        ("or parne marko parta. or fasko fasto.", "say the whole sentence"),
        ("ar al parne il karyo nara. ar ak wo. ar karyo.", "say ol or il"),
        ("ar il karyo ox parne.", "exactly one"),
        ("ar rafe karyo nara. ar il karyo ox rafe.", "exactly one"),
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
        "ar al parne il karyo nara. as ol karyo? ar ak ol karyo.",
        "ar al parne il karyo nara. ar il karyo ox parne.",
        "ar al parne il karyo nara. ar wi rafe. ar karyo.",
        "ar xe karyo nara? ar al parne il karyo.",
        "ar ak al parne il karyo ox parne nara. ar il karyo ox parne.",
        "ar rafe karyo nara. as ol karyo? ar ha. ar al parne.",
        "or parne marko parta. or marke parno.",
        "or rati ux narpontaspi ux parne pakwa. os xi tampi ux?",
        "ar xe karyo nara? ar al parne il karyo ha.",
        "ar rafe karyo nara. as ol karyo? ar ak uk ha. ar al parne.",
        "ar rafe karyo nara. as ol karyo? as xe? ar ak ha. ar al parne.",
        "ar rafe karyo nara. as ol karyo? as wo? ar ak wo. ar al parne.",
        "ar al kani ux we maha. as xi paxi ux? ar narpontaspi ux.",
        "ar al kani ux we maha. ar ak al kani ux.",
        "ar al kani ux we maha. ar al rati ux.",
        "ar al kani ux il karyo ox kani nara. ar al narpi ux al kani ux.",
        "ar al kani ux il karyo ox kani nara. ar al kani ux al narpi ux."
        " ar al kani ux al narpi ux. ar il karyo ox narpi ox kani.",
        "ar al kani ux we il karyo nara. ar il karyo ox kani.",
        "ar xi tampi ux we maha? ar al kani ux.",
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
        "or rati",
        "or mawi",
        "or ak",
        "or en marko",
        "or rakwo ak marko",
        "or marko or rakwo",
        "or marko in or rakwo",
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


@pytest.mark.parametrize(
    ("sentence", "reply", "full"),
    [
        ("or parne marko parta", "os xo", "parne xo parta"),
        ("or parne marko parta", "or ak marko", "ak parne marko parta"),
        ("or parne marko parta", "or marke parno", "marke parno parta"),
        ("or parne ak marko parta", "os xo", "parne ak xo parta"),
        ("or parne ak salsa", "os en xa ux", "en xa ux parne ak salsa"),
        ("or marko pakwa", "or rati ux", "rati ux marko pakwa"),
        ("os xi ux marko pakwa", "or kani ux", "kani ux marko pakwa"),
    ],
)
def test_short_reply_is_read_in_full(
    sentence: str, reply: str, full: str
) -> None:
    said, pieces = (parses(t)[0][1][0][1][-1][1] for t in (sentence, reply))
    assert spoken(complete(said, pieces)) == full


def spoken(parts: list) -> str:
    return " ".join(
        p.text if isinstance(p, Word) else spoken(p[1]) for p in parts
    )
