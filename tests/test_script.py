"""The script loses nothing, and the font draws what the module draws."""

import random
import re
from functools import cache
from io import BytesIO
from itertools import product
from pathlib import Path

import pytest
import uharfbuzz as hb
from fontTools.ttLib import TTFont

from conlang.font import LEAN, SCALE, build
from conlang.plates import plates
from conlang.script import Piece, draw, outline, pieces
from conlang.words import CODAS, MEDIALS, ONSETS, PRONOUNS, VOWELS

ROOT = Path(__file__).parents[1]
FONTS = ROOT / "assets" / "font"
ROOTS = ["".join(r) for r in product(ONSETS, VOWELS, MEDIALS, VOWELS)]
SMALL = [
    *("".join(p) for p in product(VOWELS, CODAS)),
    *("".join(p) for p in product(PRONOUNS, VOWELS)),
]


def compounds(count: int) -> list[str]:
    pick = random.Random(7)

    return ["n".join(pick.choices(ROOTS, k=3)) for _ in range(count)]


def names(count: int) -> list[str]:
    pick = random.Random(7)
    letters = "abcdefghijklmnopqrstuvwxyz"

    return [
        "".join(
            pick.choice(letters.upper() if i == 0 else letters + "AFT")
            for i in range(pick.randint(1, 9))
        )
        for _ in range(count)
    ]


def read_back(drawn: list[tuple[str, str]]) -> str:
    """Spell a word from what the eye sees: each letter and where it is."""
    text, last = "", "start"
    for letter, place in drawn:
        if place == "down" and last in ("start", "up"):
            text += "a"
        if place == "up" and last == "down":
            text += "a"
        if place == "up" and last != "start":
            text += "n"
        text += letter
        last = place
    if last == "up" or (last == "down" and len(text) > 2):
        text += "a"

    return text


def seen(word: str) -> list[tuple[str, str]]:
    return [(p.letter, p.kind) for p in pieces(word) if p.letter]


@pytest.mark.parametrize("words", [ROOTS, SMALL, compounds(3000), names(3000)])
def test_every_word_reads_back(words: list[str]) -> None:
    for word in words:
        assert read_back(seen(word)) == word


def test_no_two_words_share_a_drawing() -> None:
    words = {*ROOTS, *SMALL, *compounds(3000), *names(3000)}
    words |= {"Af", "Att", "Tt", "F", "Stra", "Astra"}
    assert len({draw(w) for w in words}) == len(words)


@cache
def shaper(style: str) -> tuple[hb.Font, list[str]]:
    path = FONTS / f"Nulsa-{style}.ttf"

    return hb.Font(hb.Face(path.read_bytes())), TTFont(path).getGlyphOrder()


def shape(text: str, style: str) -> tuple[list[str], int]:
    font, order = shaper(style)
    buffer = hb.Buffer()
    buffer.add_str(text)
    buffer.guess_segment_properties()
    hb.shape(font, buffer)
    glyphs = [order[g.codepoint] for g in buffer.glyph_infos]

    return glyphs, sum(p.x_advance for p in buffer.glyph_positions)


def glyph_of(piece: Piece) -> str:
    stem = f"{piece.letter}.{piece.kind}" if piece.letter else piece.kind

    return f"{stem}.{piece.after}" if piece.after else stem


@pytest.mark.parametrize("style", ["Regular", "Italic"])
def test_font_shapes_words_as_the_module_does(style: str) -> None:
    pick = random.Random(3).sample(ROOTS, 1500)
    for word in [*pick, *SMALL, *compounds(400), *names(400)]:
        glyphs, width = shape(word, style)
        shown = [
            re.sub(r"\.v[12]", ".vowel", g)
            for g in glyphs
            if g not in ("a.v1", "a.v2", "n.seam")
        ]
        wanted = pieces(word)
        assert shown == [glyph_of(p) for p in wanted], word
        assert width == sum(round(outline(p)[1] * SCALE) for p in wanted)


def test_font_shapes_a_sentence() -> None:
    text = "or al Quito marko we parta. ur ha! os xo?"
    glyphs, _ = shape(text, "Regular")
    assert ".notdef" not in glyphs
    assert glyphs.count("lead") == 10


@pytest.mark.parametrize(
    ("style", "slant"), [("Regular", 0), ("Italic", LEAN)]
)
def test_built_fonts_are_current(style: str, slant: float) -> None:
    """If this fails, run `uv run python -m conlang.font`."""
    fresh = BytesIO()
    build(slant).font.save(fresh)
    old, new = TTFont(FONTS / f"Nulsa-{style}.ttf"), TTFont(fresh)
    for table in ("cmap", "glyf", "hmtx", "GSUB", "name"):
        assert old.reader[table] == new.reader[table], table


def test_spaces_survive_and_unknown_signs_are_refused() -> None:
    assert [p.letter for p in pieces("ha  ha")].count(" ") == 2
    for text in ("or wo José.", "Xi'an", "or\tha", "or ٢ ha"):
        with pytest.raises(ValueError, match=r"sign|word"):
            draw(text)


def test_plates_are_current() -> None:
    """If this fails, run `uv run python -m conlang.plates`."""
    for name, svg in plates().items():
        assert (ROOT / f"assets/script/{name}.svg").read_text() == svg, name
