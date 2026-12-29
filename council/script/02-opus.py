"""Opus, round 1: one unbroken line, with roots above and below it."""

import re
import sys

H = 62
# Width, then one stroke from (0, 0) to (width, 0). Negative y is up.
CONSONANTS = {
    "t": (26, "M0 0H26M13 0V-62"),
    "p": (52, "M0 0Q6 0 6 -7V-40A20 22 0 0 1 46 -40V-7Q46 0 52 0"),
    "k": (50, "M0 0Q8 0 8 -8V-62C10 -34 22 -4 50 0"),
    "m": (
        54,
        "M0 0H14Q20 0 19 -6C18 -12 14 -14 11 -18A21 21 0 1 1 43 -18"
        "C40 -14 36 -12 35 -6Q34 0 40 0H54",
    ),
    "n": (50, "M0 0Q6 0 6 -7V-18A16 16 0 0 1 38 -18V-62V-7Q38 0 46 0H50"),
    "s": (
        58,
        "M0 0C26 -2 12 -62 40 -62C58 -62 56 -36 42 -36C28 -36 34 0 58 0",
    ),
    "l": (
        46,
        "M0 0C24 0 38 -30 36 -48C35 -64 15 -64 13 -48C11 -30 24 0 46 0",
    ),
    "r": (50, "M0 0Q6 0 6 -7V-62C8 -26 42 -26 44 -62V-7Q44 0 50 0"),
    "f": (42, "M0 0H42M12 0V-62M30 0V-62"),
    "w": (52, "M0 0H52M4 -58C4 -20 12 0 26 0S48 -20 48 -58"),
    "y": (48, "M0 0H48M24 0V-58M3 -36C4 -52 14 -60 24 -60S44 -52 45 -36"),
    "h": (38, "M0 0H38M19 -26A10.5 10.5 0 1 1 19.1 -26"),
    "x": (50, "M0 0Q6 0 9 -5L42 -60H8L41 -5Q44 0 50 0"),
}
VOWELS = {
    "a": (20, "M0 0H20"),
    "e": (36, "M0 0C12 0 9 -20 18 -20S24 0 36 0"),
    "i": (50, "M0 0C10 0 8 -17 15 -17S20 -2 25 -2S28 -17 35 -17S40 0 50 0"),
    "o": (36, "M0 0C22 0 30 -6 30 -13C30 -27 6 -27 6 -13C6 -6 14 0 36 0"),
    "u": (36, "M0 0C12 0 9 20 18 20S24 0 36 0"),
}
# Letters only names have: a home letter and a number of dots above it.
FOREIGN = {
    "b": ("p", 1),
    "d": ("t", 1),
    "g": ("k", 1),
    "q": ("k", 2),
    "v": ("f", 1),
    "z": ("s", 1),
    "c": ("s", 2),
    "j": ("y", 1),
}
AXES = {
    "M": "xy",
    "L": "xy",
    "H": "x",
    "V": "y",
    "C": "xyxyxy",
    "S": "xyxy",
    "Q": "xyxy",
    "A": "ab0fgxy",
}
ONSET = "[ptkmnslrf]"
CLUSTER = "mp|n[tksy]|l[ptkmsy]|r[ptkmnsy]|s[ptk]|kw"
ROOT = re.compile(
    f"({ONSET})([aeiou])((?:{CLUSTER})|[ptkmnslrfhwyx])([aeiou])"
    f"(?=n{ONSET}|$)"
)
LEAD, SPACE = 8, 24


class Pen:
    def __init__(self) -> None:
        self.x = 12.0
        self.paths: list[str] = []

    def put(
        self, sign: tuple[float, str], *, below: bool = False, squeeze: float = 1
    ) -> None:
        width, path = sign
        sy = -1 if below else 1
        out, axis, i = [], "", 0
        for token in re.findall(r"[A-Z]|-?\d+(?:\.\d+)?", path):
            if token.isalpha():
                axis, i = AXES[token], 0
                out.append(token)
                continue
            kind, value = axis[i % len(axis)], float(token)
            i += 1
            if kind == "x":
                value = value * squeeze + self.x
            elif kind == "y":
                value *= sy
            elif kind == "a":
                value *= squeeze
            elif kind == "g" and below:
                value = 1 - value
            out.append(f"{value:.5g}")
        self.paths.append(" ".join(out))
        self.x += width * squeeze

    def dot(self, x: float, y: float) -> None:
        self.paths.append(f"M{x:.5g} {y - 1}V{y + 1}")

    def line(self, width: float = LEAD) -> None:
        self.put((width, f"M0 0H{width}"))


def name(pen: Pen, word: str) -> None:
    for letter in word:
        low = letter.lower()
        start = pen.x
        if low in VOWELS:
            pen.put(VOWELS[low])
        else:
            home, dots = FOREIGN.get(low, (low, 0))
            pen.put(CONSONANTS[home])
            middle = (start + pen.x) / 2
            for k in range(dots):
                pen.dot(middle + (k - (dots - 1) / 2) * 16, -H - 14)
        if letter.isupper():
            pen.dot((start + pen.x) / 2, 32)


def root(pen: Pen, match: re.Match[str]) -> None:
    first, respect, middle, last = match.groups()
    pen.put(CONSONANTS[first])
    pen.put(VOWELS[respect])
    for letter in middle:
        pen.put(
            CONSONANTS[letter],
            below=True,
            squeeze=0.78 if len(middle) == 2 else 1,
        )
    pen.put(VOWELS[last])


def word(pen: Pen, text: str) -> None:
    pen.line()
    if text[0].isupper():
        name(pen, text)
    elif len(text) == 2 and text[0] in VOWELS:
        pen.put(VOWELS[text[0]])
        pen.put(CONSONANTS[text[1]], below=True)
    elif len(text) == 2:
        pen.put(CONSONANTS[text[0]])
        pen.put(VOWELS[text[1]])
    else:
        at = 0
        while at < len(text):
            found = ROOT.match(text, at)
            if not found:
                raise ValueError(f"not a Nulsa word: {text}")
            root(pen, found)
            at = found.end() + 1
    pen.line()


def draw(text: str, weight: float = 6) -> str:
    pen = Pen()
    for token in re.findall(r"[A-Za-z]+|[.?!,]", text):
        if token.isalpha():
            word(pen, token)
            pen.x += SPACE
            continue
        pen.x -= SPACE - 14
        x = pen.x
        if token == ".":
            pen.dot(x, 0)
        elif token == "?":
            pen.dot(x, -14)
            pen.dot(x, 14)
        elif token == "!":
            pen.paths.append(f"M{x} -26V26")
        else:
            pen.paths.append(f"M{x} 0V14")
        pen.x += 34
    width = pen.x + 4
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" '
        f'viewBox="0 -84 {width:.0f} 168" height="168" width="{width:.0f}">'
        f'<path d="{" ".join(pen.paths)}" fill="none" stroke="#000" '
        f'stroke-width="{weight}" stroke-linecap="round" '
        'stroke-linejoin="round"/></svg>'
    )


if __name__ == "__main__":
    with open(sys.argv[2], "w") as out:
        out.write(draw(sys.argv[1]))
