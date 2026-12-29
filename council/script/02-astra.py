"""Palinlanya, a pen alphabet for Nulsa."""

import sys
from pathlib import Path

SIGNS: dict[str, tuple[int, str]] = {
    "p": (56, "M0 90 Q0 8 56 0 Q56 54 5 54"),
    "t": (53, "M0 18 L53 0 Q53 61 0 90 V47"),
    "k": (57, "M0 0 Q57 0 57 42 L0 42 Q0 90 47 90"),
    "m": (65, "M0 90 V30 Q25 0 65 0 Q65 72 30 90 V40"),
    "n": (47, "M47 0 Q-46 47 47 90"),
    "f": (54, "M54 0 V90 Q0 90 0 47 H26"),
    "s": (56, "M56 0 Q0 0 0 45 Q54 45 54 90"),
    "x": (56, "M0 0 Q0 86 56 90 V0 M56 46 H9"),
    "h": (62, "M0 0 Q62 0 62 90 L6 58 L34 36"),
    "l": (47, "M0 0 L0 90 Q47 78 47 34"),
    "r": (56, "M56 90 V0 Q-10 10 2 58 L28 36"),
    "w": (65, "M0 90 V0 Q33 0 33 51 Q65 51 65 0"),
    "y": (62, "M0 90 Q52 80 52 0 Q-42 38 62 64"),
    "a": (40, "M0 90 Q33 87 40 48"),
    "e": (39, "M0 90 V46 Q39 46 39 90"),
    "i": (34, "M0 46 L34 90"),
    "o": (39, "M0 90 Q0 46 39 46 V90 Z"),
    "u": (40, "M0 46 Q0 90 40 90 V46"),
    ".": (5, "M0 85h4"),
    ",": (10, "M10 77 Q10 96 0 105"),
    "!": (5, "M0 0V58 M0 85h4"),
    "?": (46, "M0 18 C0 -8 46 -8 46 18 S22 35 22 58 M22 85h4"),
    "0": (52, "M26 0 C61 0 61 90 26 90 S-9 0 26 0 Z"),
    "1": (36, "M0 18 L24 0 V90 M6 90 H36"),
    "2": (52, "M0 22 C0 -9 52 -9 52 20 Q52 38 0 90 H52"),
    "3": (52, "M0 0 H50 L18 39 C65 35 61 106 0 86"),
    "4": (56, "M42 90 V0 L0 62 H56"),
    "5": (52, "M48 0 H6 L2 39 C68 19 68 109 0 86"),
    "6": (52, "M43 0 Q0 16 0 64 C0 99 52 99 52 64 S0 29 0 64"),
    "7": (52, "M0 0 H52 L12 90 M8 43 H49"),
    "8": (
        52,
        "M26 42 C-4 42 -4 0 26 0 S56 42 26 42 C-9 42 -9 90 26 90 S61 42 26 42",
    ),
    "9": (52, "M9 90 Q52 74 52 26 C52 -9 0 -9 0 26 S52 61 52 26"),
}

BARRED: dict[str, str] = dict(zip("bdgvzcqj", "ptkfslny", strict=True))
VOWELS: str = "aeiou"
TUCK: dict[str, int] = {"p": 31, "t": 20, "w": 32, "m": 9}
KERN: dict[str, int] = {"p": 13, "t": 4, "w": 9}


def draw(text: str) -> str:
    """Draw one line of ASCII Nulsa as a standalone SVG."""
    paths = []
    x = 12
    previous = ""
    for letter in text:
        if letter == " ":
            x += 46
            previous = ""
            continue

        if letter.isupper():
            paths.append(f'<path d="M{x} 25h4 M{x} 61h4"/>')
            x += 29

        key = letter.lower()
        sign = BARRED.get(key, key)
        width, stroke = SIGNS[sign]
        y = 0
        if sign in VOWELS:
            if not previous.isalpha():
                y = -45
            elif not letter.isupper():
                spacing = TUCK if sign in "ao" else KERN
                x -= spacing.get(previous, 0)

        if key in BARRED:
            stroke += " M6 -22 H43"

        paths.append(f'<path transform="translate({x} {y})" d="{stroke}"/>')
        x += width + 24
        previous = sign

    width = x + 18
    top = -35 if any(c in BARRED for c in text.lower()) else -12
    height = 115 - top if "," in text else 102 - top

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" '
        f'height="{height}" viewBox="0 {top} {width} {height}">'
        f'<rect y="{top}" width="{width}" height="{height}" fill="white"/>'
        '<g transform="matrix(1 0 -0.34 1 31 0)" fill="none" '
        'stroke="black" stroke-width="10" stroke-linecap="round">'
        + "".join(paths)
        + "</g></svg>"
    )


if __name__ == "__main__":
    _, line, output = sys.argv
    Path(output).write_text(draw(line), encoding="utf-8")
