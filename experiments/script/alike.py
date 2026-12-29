"""How alike do two signs look at 16 px? 1 is the same picture.

uv run --with svgelements --with numpy --with scipy --with pillow python \
    experiments/script/alike.py [font.ttf]

A font file adds its Latin letters, measured the same way.
"""

import sys
from itertools import combinations

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter
from svgelements import Move
from svgelements import Path as Curve

from conlang.script import CONSONANTS, RIPPLES, WEIGHT, Piece, outline
from conlang.words import CLUSTERS

FINE, WIDE, HIGH = 8, 40, 24
UNIT = 16 * 7.6 / 1000 * FINE
Picture = np.ndarray


def soften(image: Image.Image) -> Picture:
    fine = np.asarray(image, float).reshape(HIGH, FINE, WIDE, FINE)

    return gaussian_filter(fine.mean((1, 3)) / 255, 0.6)


def blank() -> Image.Image:
    return Image.new("L", (WIDE * FINE, HIGH * FINE), 0)


def picture(letters: str, kind: str) -> Picture:
    """The letters on a short stretch of line."""
    image, x = blank(), 0.0
    pen, half = ImageDraw.Draw(image), WEIGHT * UNIT / 2
    steps = [Piece("", "lead")]
    for letter in letters:
        steps.append(Piece(letter, kind, steps[-1].ends))
    steps.append(Piece("", "tail", steps[-1].ends))
    for step in steps:
        path, width = outline(step)
        for sub in Curve(path).as_subpaths():
            points = [
                ((at.x + x) * UNIT + 8 * FINE, at.y * UNIT + 12 * FINE)
                for part in Curve(sub)
                if not isinstance(part, Move)
                for at in (part.point(k / 24) for k in range(25))
            ]
            pen.line(points, fill=255, width=round(2 * half), joint="curve")
            for px, py in (points[0], points[-1]):
                pen.ellipse(
                    [px - half, py - half, px + half, py + half], fill=255
                )
        x += width

    return soften(image)


def alike(one: Picture, other: Picture) -> float:
    size = np.sqrt((one**2).sum() * (other**2).sum())

    return max(
        (one * np.roll(other, shift, 1)).sum() / size for shift in range(-5, 6)
    )


def report(title: str, signs: dict[str, Picture]) -> None:
    pairs = sorted(
        (
            (alike(signs[a], signs[b]), f"{a}/{b}")
            for a, b in combinations(signs, 2)
        ),
        reverse=True,
    )
    print(title, *(f"{pair} {score:.2f}" for score, pair in pairs[:12]))


def main() -> None:
    report("above:", {c: picture(c, "up") for c in CONSONANTS})
    middles = [*CONSONANTS, *CLUSTERS]
    report("below:", {c: picture(c, "down") for c in middles})
    ripples = {c: picture(c, "vowel") for c in RIPPLES}
    report("vowels:", {**ripples, "a": picture("", "vowel")})
    if len(sys.argv) > 1:
        font = ImageFont.truetype(sys.argv[1], 16 * FINE)
        latin = {}
        for c in "abcdefghijklmnopqrstuvwxyz":
            image = blank()
            ImageDraw.Draw(image).text((8 * FINE, FINE), c, 255, font)
            latin[c] = soften(image)
        report("Latin:", latin)


if __name__ == "__main__":
    main()
