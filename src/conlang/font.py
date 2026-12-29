"""Build the Nulsa font: ordinary Latin letters in, the script out.

The rules live in `ccmp`, which browsers never switch off. They work in four
steps: mark names, give every other letter its place in the word, add the
stroke that leads in and out, then join each letter to the one before.
"""

import math
from io import StringIO
from pathlib import Path
from string import ascii_lowercase, ascii_uppercase

import pathops
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.svgLib.path import parse_path

from conlang.script import (
    CONSONANTS,
    LEAN,
    MARKS,
    RIPPLES,
    WEIGHT,
    Piece,
    outline,
)

OUT = Path(__file__).parents[2] / "assets" / "font"
SCALE = 7.6
WATERLINE = 250
ASCENT, DESCENT = 900, 320
LICENSE = "CC BY 4.0, https://creativecommons.org/licenses/by/4.0/"
JOINS = ("", "u", "d")
MARK_NAMES = {".": "period", ",": "comma", "?": "question", "!": "exclam"}
VOWELS = "aeiou"


def parts() -> dict[str, Piece | None]:
    """Every glyph by name. None is a letter that is typed but not drawn."""
    found: dict[str, Piece | None] = {}
    for after in JOINS:
        end = f".{after}" if after else ""
        for c in CONSONANTS:
            found[f"{c}.up{end}"] = Piece(c, "up", after)
            found[f"{c}.down{end}"] = Piece(c, "down", after)
        for c in RIPPLES:
            found[f"{c}.v1{end}"] = Piece(c, "vowel", after)
            found[f"{c}.v2{end}"] = Piece(c, "vowel", after)
        for c in ascii_lowercase + ascii_uppercase:
            found[f"{c}.name{end}"] = Piece(c, "name", after)
        found[f"tail{end}"] = Piece("", "tail", after)
    found["lead"] = Piece("", "lead")
    found |= {"a.v1": None, "a.v2": None, "n.seam": None}

    return found


def rules(glyphs: dict[str, Piece | None]) -> str:
    def names(*ends: str) -> list[str]:
        return [g for g in glyphs if g.partition(".")[2].startswith(ends)]

    def pick(stems: str, end: str) -> str:
        return "[" + " ".join(f"{c}.{end}" for c in stems) + "]"

    cons, vowels = "".join(CONSONANTS), VOWELS
    lower, upper = ascii_lowercase, ascii_uppercase
    letters = [
        g for g in glyphs if g.count(".") == 1 and not g.startswith("tail")
    ]
    drawn = [g for g in (*letters, "tail") if glyphs.get(g)]
    up = [g for g, p in glyphs.items() if p and p.ends == "u"]
    down = [g for g, p in glyphs.items() if p and p.ends == "d"]
    fea = StringIO()
    fea.write(f"""
languagesystem DFLT dflt;
languagesystem latn dflt;
@CON = [{" ".join(cons)}];
@VOW = [{" ".join(vowels)}];
@LOWER = [{" ".join(lower)}];
@UPPER = [{" ".join(upper)}];
@NAMED = [{" ".join(names("name"))}];
@LETTER = [{" ".join(letters)}];
@DRAWN = [{" ".join(drawn)}];
@ENDS_UP = [{" ".join(up)}];
@ENDS_DOWN = [{" ".join(down)}];
lookup LEAD {{ {" ".join(f"sub {g} by lead {g};" for g in letters)} }} LEAD;
lookup TAIL {{ {" ".join(f"sub {g} by {g} tail;" for g in letters)} }} TAIL;
feature ccmp {{
  lookup CAPITALS {{ sub @UPPER by {pick(upper, "name")}; }} CAPITALS;
  lookup NAMES {{ sub @NAMED @LOWER' by {pick(lower, "name")}; }} NAMES;
  lookup PLACES {{
    sub {pick(cons, "up")} @VOW' by {pick(vowels, "v1")};
    sub {pick(cons, "down")} @VOW' by {pick(vowels, "v2")};
    sub {pick(vowels, "v1")} @CON' by {pick(cons, "down")};
    sub {pick(cons, "down")} @CON' by {pick(cons, "down")};
    sub {pick(vowels, "v2")} n' by n.seam;
    sub n.seam @CON' by {pick(cons, "up")};
    sub @VOW' by {pick(vowels, "v1")};
    sub @CON' by {pick(cons, "up")};
  }} PLACES;
  lookup STARTS {{
    ignore sub @LETTER @LETTER';
    sub @LETTER' lookup LEAD;
  }} STARTS;
  lookup ENDS {{
    ignore sub @LETTER' @LETTER;
    sub @LETTER' lookup TAIL;
  }} ENDS;
  lookup JOINS {{
""")
    silent = {"u": ("", "a.v1"), "d": ("", "a.v2", "a.v2 n.seam")}
    for after, gaps in silent.items():
        before = "@ENDS_UP" if after == "u" else "@ENDS_DOWN"
        joined = " ".join(f"{g}.{after}" for g in drawn)
        for gap in gaps:
            fea.write(f"    sub {before} {gap} @DRAWN' by [{joined}];\n")
    fea.write("  } JOINS;\n} ccmp;\n")

    return fea.getvalue()


def glyph(piece: Piece | None, slant: float):
    pen = TTGlyphPen(None)
    if piece is None:
        return pen.glyph(), 0
    path, width = outline(piece)
    ink = pathops.Path()
    if path:
        parse_path(path, ink.getPen(glyphSet=None))
        ink.stroke(
            WEIGHT, pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN, 4
        )
        ink.convertConicsToQuads()
        lean = math.tan(math.radians(slant)) * SCALE
        ink = ink.transform(SCALE, 0, -lean, -SCALE, 0, 0)
        ink = ink.transform(1, 0, 0, 1, 0, WATERLINE)
        ink.simplify(fix_winding=True)
        ink.draw(Cu2QuPen(pen, 0.8, reverse_direction=False))

    return pen.glyph(), round(width * SCALE)


def missing():
    """An empty box, for a character the font does not have."""
    pen = TTGlyphPen(None)
    for box in ([60, 0, 440, 500], [110, 50, 390, 450]):
        left, low, right, high = box
        corners = [(left, low), (left, high), (right, high), (right, low)]
        if left > 60:
            corners.reverse()
        pen.moveTo(corners[0])
        for corner in corners[1:]:
            pen.lineTo(corner)
        pen.closePath()

    return pen.glyph(), 500


def build(slant: float = 0) -> FontBuilder:
    shaped = parts()
    typed = {c: Piece(c, "name") for c in ascii_lowercase + ascii_uppercase}
    marks = {MARK_NAMES.get(c, f"digit{c}"): c for c in MARKS}
    every = {
        ".notdef": None,
        "space": Piece(" ", "mark"),
        **typed,
        **{name: Piece(c, "mark") for name, c in marks.items()},
        **shaped,
    }
    drawn = {name: glyph(piece, slant) for name, piece in every.items()}
    drawn[".notdef"] = missing()

    style = "Italic" if slant else "Regular"
    made = FontBuilder(1000, isTTF=True)
    made.setupGlyphOrder(list(every))
    made.setupCharacterMap(
        {32: "space", 160: "space"}
        | {ord(c): c for c in typed}
        | {ord(c): name for name, c in marks.items()}
    )
    made.setupGlyf({name: g for name, (g, _) in drawn.items()})
    glyf = made.font["glyf"]
    made.setupHorizontalMetrics(
        {
            name: (width, getattr(glyf[name], "xMin", 0))
            for name, (_, width) in drawn.items()
        }
    )
    made.setupHorizontalHeader(ascent=ASCENT, descent=-DESCENT)
    made.setupNameTable(
        {
            "familyName": "Nulsa",
            "styleName": style,
            "uniqueFontIdentifier": f"Nulsa-{style}-1.000",
            "fullName": f"Nulsa {style}",
            "psName": f"Nulsa-{style}",
            "version": "Version 1.000",
            "licenseDescription": LICENSE,
        }
    )
    made.setupOS2(
        version=4,
        sTypoAscender=ASCENT,
        sTypoDescender=-DESCENT,
        sTypoLineGap=0,
        usWinAscent=ASCENT,
        usWinDescent=DESCENT,
        fsSelection=(1 if slant else 1 << 6) | 1 << 7,
        sxHeight=round(WATERLINE + 25 * SCALE),
        sCapHeight=round(WATERLINE + 58 * SCALE),
    )
    made.setupPost(italicAngle=-slant, underlinePosition=-280)
    made.font["head"].macStyle = 2 if slant else 0
    addOpenTypeFeaturesFromString(made.font, rules(shaped))

    return made


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for name, slant in (("Nulsa-Regular", 0), ("Nulsa-Italic", LEAN)):
        font = build(slant).font
        font.save(OUT / f"{name}.ttf")
        font.flavor = "woff2"
        font.save(OUT / f"{name}.woff2")


if __name__ == "__main__":
    main()
