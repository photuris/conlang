"""Astra's second hand for the council draft."""

import re
import sys
from itertools import product
from pathlib import Path
from xml.etree import ElementTree

Sign = tuple[int, str, str, str, str]


# Vertical joins meet at y = -8. Horizontal joins meet on the waterline.
def shapes(height: int = 58) -> dict[str, Sign]:
    return {
        "t": (0, f"M0 -8V{-height}V-8", "v", "v", ""),
        "f": (39, f"M0 -8V{-height}L39 -30C23 -16 21 0 39 0", "v", "h", ""),
        "p": (
            38,
            f"M0 -8V-33C0 -51 9 {-height} 19 {-height}S38 -50 38 -33V-8",
            "v",
            "v",
            "",
        ),
        "k": (43, f"M0 0Q19 0 43 {-height}V-8", "h", "v", ""),
        "m": (
            37,
            f"M0 -8Q-4 -52 39 {-height}Q39 -24 1 -23Q37 -23 37 -8",
            "v",
            "v",
            "",
        ),
        "n": (38, f"M0 -8C0 -31 6 -35 38 -35V{-height}V-8", "v", "v", ""),
        "s": (
            52,
            f"M0 0C17 0 2 {-height} 33 {-height}C54 {-height} "
            "52 -30 33 -30C18 -30 29 0 52 0",
            "h",
            "h",
            "",
        ),
        "l": (
            46,
            "M0 0C18 0 37 -26 37 -43C37 -64 9 -64 9 -43C9 -26 28 0 46 0",
            "h",
            "h",
            "",
        ),
        "r": (39, f"M0 -8V{-height}Q6 -13 39 -47V-8", "v", "v", ""),
        "x": (
            48,
            f"M0 0Q13 0 44 {-height}Q23 -51 4 {-height}Q35 0 48 0",
            "h",
            "h",
            "",
        ),
        "w": (
            52,
            f"M0 0C18 0 33 -11 33 -28Q33 {-height} 1 {-height}"
            "Q1 -25 33 -26Q52 -26 52 -8",
            "h",
            "v",
            "",
        ),
        "y": (0, "M0 -8V-31A14 14 0 1 1 0.1 -31V-8", "v", "v", ""),
        "h": (38, "M0 0H38", "h", "h", "M19 -23A13 13 0 1 1 19.1 -23"),
    }


V: dict[str, tuple[int, str]] = {
    "e": (37, "M0 0C10 0 8 -23 19 -23S27 0 37 0"),
    "u": (37, "M0 0C10 0 8 23 19 23S27 0 37 0"),
    "i": (32, "M0 0H32M9 -18L23 18"),
    "o": (38, "M0 0C18 0 32 -7 32 -15C32 -31 6 -31 6 -15C6 -7 20 0 38 0"),
}
AX: dict[str, str] = {
    "M": "xy",
    "L": "xy",
    "H": "x",
    "V": "y",
    "C": "xyxyxy",
    "S": "xyxy",
    "Q": "xyxy",
    "A": "rr0fgxy",
}
FOREIGN: dict[str, tuple[str, int]] = {
    "b": ("p", 1),
    "d": ("t", 1),
    "g": ("k", 1),
    "q": ("k", 2),
    "v": ("f", 1),
    "z": ("s", 1),
    "c": ("s", 2),
    "j": ("y", 1),
}

DIGITS: dict[str, str] = {
    "0": "M18 -32C-5 -32 -5 32 18 32S41 -32 18 -32",
    "1": "M4 -18L20 -32V32M5 32H35",
    "2": "M0 -15C0 -38 36 -38 36 -16Q36 -3 0 32H36",
    "3": "M0 -32H35L12 -6C45 -10 43 45 0 29",
    "4": "M30 32V-32L0 12H39",
    "5": "M35 -32H4L2 -5C49 -19 49 44 0 29",
    "6": "M30 -32Q0 -20 0 14C0 38 36 38 36 14S0 -10 0 14",
    "7": "M0 -32H36L9 32M7 0H33",
    "8": "M18 -2C-4 -2 -4 -32 18 -32S40 -2 18 -2"
    "C-6 -2 -6 32 18 32S42 -2 18 -2",
    "9": "M6 32Q36 20 36 -14C36 -38 0 -38 0 -14S36 10 36 -14",
}
PUNCT: dict[str, str] = {
    "!": "M0 -25V25",
    ",": "M2 0Q2 13 -6 19",
}


class Pen:
    def __init__(
        self, sh: dict[str, Sign], height: int = 58, hair: int = 24
    ) -> None:
        self.x = 16
        self.o: list[str] = []
        self.end = ("h", 0)
        self.sh = sh
        self.height = height
        self.hair = hair

    def put(self, path: str, side: int = 1) -> None:
        # Reflection reverses the sweep of an SVG arc.
        axes = ""
        i = 0
        for token in re.findall(r"[A-Z]|-?\d+(?:\.\d+)?", path):
            if token.isalpha():
                axes = AX[token]
                i = 0
                self.o.append(token)
                continue
            axis = axes[i % len(axes)]
            i += 1
            value = float(token) if "." in token else int(token)
            if axis == "x":
                value += self.x
            elif axis == "y":
                value *= side
            elif axis == "g" and side < 0:
                value = 1 - value
            self.o.append(f"{value}")

    def flat(self, width: int) -> None:
        self.tohoriz()
        self.put(f"M0 0H{width}")
        self.x += width

    def tohoriz(self) -> None:
        style, side = self.end
        if style == "v":
            self.put("M0 -8Q0 0 8 0", side)
            self.x += 8
        self.end = ("h", 0)

    def cons(self, c: str, side: int) -> None:
        width, body, entry, exit_style, extra = self.sh[c]
        style, last_side = self.end
        if entry == "h":
            self.tohoriz()
        elif style == "h":
            if c == "y":
                self.flat(13)
            self.put("M0 0Q8 0 8 -8", side)
            self.x += 8
        elif last_side == side:
            gap = self.hair + (8 if c == "y" else 0)
            self.put(f"M0 -8C0 1 {gap} 1 {gap} -8", side)
            self.x += gap
        else:
            self.put("M0 8V-8", side)
        self.put(body, side)
        if extra:
            self.put(extra, side)
        self.x += width
        self.end = (exit_style, side)
        if c == "y":
            self.flat(11)

    def vowel(self, v: str) -> None:
        if v == "a":
            return
        self.tohoriz()
        width, path = V[v]
        self.put(path)
        self.x += width

    def dot(self, x: int, y: int) -> None:
        self.o.append(f"M{x - 4} {y}a4 4 0 1 0 8 0a4 4 0 1 0 -8 0")


ON: str = "ptkmnslrf"
CLUSTERS: list[str] = (
    "mp nt nk ns ny lp lt lk lm ls ly rp rt rk rm rn rs ry sp st sk kw".split()
)
RT: re.Pattern[str] = re.compile(
    f"([{ON}])([aeiou])({'|'.join(CLUSTERS)}|[{ON}hwyx])([aeiou])(?=n[{ON}]|$)"
)


def name(p: Pen, text: str) -> None:
    for ch in text:
        c = ch.lower()
        start = p.x
        home, dots = FOREIGN.get(c, (c, 0))
        if c == "a":
            p.flat(30)
            p.dot(start + 15, -20)
        elif c in V:
            p.vowel(c)
        else:
            p.cons(home, 1)
            p.tohoriz()
        middle = (start + p.x) // 2
        for i in range(dots):
            p.dot(middle + (2 * i - dots + 1) * 11, -p.height - 15)
        if ch.isupper():
            p.dot(middle, 44)
        p.flat(9)


def word(p: Pen, t: str, lead: int = 7, tail: int = 9) -> None:
    p.flat(lead)
    if t[0].isupper():
        name(p, t)
    elif len(t) == 2 and t[0] in "aeiou":
        p.vowel(t[0])
        p.cons(t[1], -1)
    elif len(t) == 2:
        p.cons(t[0], 1)
        p.vowel(t[1])
    else:
        i = 0
        while i < len(t):
            match = RT.match(t, i)
            if not match:
                raise ValueError(t)
            first, respect, middle, role = match.groups()
            p.cons(first, 1)
            p.vowel(respect)
            for letter in middle:
                if middle == "kw" and letter == "w":
                    p.flat(12)
                p.cons(letter, -1)
            p.vowel(role)
            i = match.end() + 1
    p.flat(tail)


def draw(
    text: str,
    weight: float = 8,
    H: int = 58,  # noqa: N803 - draft keyword
    slant: float = 11,
    space: int = 31,
    hair: int = 24,
) -> str:
    """Render one line. Slant is measured in degrees from vertical."""
    p = Pen(shapes(H), H, hair)
    for token in re.findall(r"[A-Za-z]+|.", text, flags=re.DOTALL):
        if token == " ":
            p.x += space
        elif token in ".?!,":
            p.x += 21
            if token == ".":
                p.dot(p.x, 0)
            elif token == "?":
                p.dot(p.x, -14)
                p.dot(p.x, 14)
            else:
                p.put(PUNCT[token])
            p.x += 10
        elif token in DIGITS:
            p.put(DIGITS[token])
            p.x += 54
        elif token.isascii() and token.isalpha():
            word(p, token)
        else:
            raise ValueError(token)
    width = p.x + 16
    h = H + 24

    return (
        '<svg xmlns="http://www.w3.org/2000/svg" '
        f'viewBox="0 {-h} {width} {2 * h}" height="{2 * h}" width="{width}">'
        f'<rect y="{-h}" width="{width}" height="{2 * h}" fill="white"/>'
        f'<path transform="skewX({-slant})" d="{" ".join(p.o)}" '
        f'fill="none" stroke="#000" stroke-width="{weight}" '
        'stroke-linecap="round" stroke-linejoin="round"/></svg>'
    )


def check() -> None:
    vowels = "aeiou"
    roots = product(ON, vowels, [*ON, *"hwyx", *CLUSTERS], vowels)
    words = ["".join(root) for root in roots]
    words.extend(v + c for v in vowels for c in "rsmlnxk" if v + c != "ok")
    words.extend(c + v for c in "wyhx" for v in vowels)
    seen: dict[str, str] = {}
    for text in words:
        svg = ElementTree.fromstring(draw(text))
        stroke = svg.find("{*}path").attrib["d"]
        assert stroke not in seen, (seen[stroke], text)
        seen[stroke] = text
    assert len(seen) == 7929
    assert draw("Af") != draw("Att")
    assert draw("Aaa") != draw("Aa")
    print(f"{len(seen)} distinct pen paths")


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]:
        check()
    else:
        _, line, output = sys.argv
        Path(output).write_text(draw(line), encoding="utf-8")
