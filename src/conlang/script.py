"""Draw Nulsa in its own script. The font is built from the same pieces."""

import math
import re
import sys
from dataclasses import dataclass
from pathlib import Path

from conlang.words import classify

HEIGHT = 58
WEIGHT = 8.0
LEAN = 11.0
BEND = 8
TURN = 24
LEAD = 7
TAIL = 10
GAP = 20


@dataclass(frozen=True)
class Sign:
    """One letter above the line. Up is negative, as in SVG.

    An upright side joins at (0, -BEND) or (width, -BEND). Any other side
    joins on the line, at (0, 0) or (width, 0). `clear` is extra line
    before the letter, where it follows a tall one or bends off the line.
    `peak` is where dots go above the letter, if that is not its middle.
    """

    width: float
    path: str
    upright_in: bool = False
    upright_out: bool = False
    clear: float = 0
    peak: float | None = None


CONSONANTS = {
    "t": Sign(0, "M0 -8V-58V-8", True, True),
    "p": Sign(36, "M0 -8V-34C0 -51 8 -58 18 -58S36 -51 36 -34V-8", True, True),
    "k": Sign(40, "M0 0Q18 0 40 -58V-8", False, True, peak=32),
    "f": Sign(42, "M0 -8V-58L37 -31C22 -17 20 0 37 0H42", True),
    "m": Sign(42, "M0 -8Q-5 -57 44 -58Q43 -20 1 -19Q42 -31 42 -8", True, True),
    "n": Sign(36, "M0 -8C0 -30 6 -34 36 -34V-58V-8", True, True),
    "s": Sign(
        50, "M0 0C17 0 2 -58 32 -58C52 -58 50 -30 32 -30C18 -30 28 0 50 0"
    ),
    "l": Sign(
        40, "M0 0C16 0 30 -24 30 -44C30 -63 10 -63 10 -44C10 -24 24 0 40 0"
    ),
    "r": Sign(38, "M0 -8V-58Q6 -14 38 -47V-8", True, True),
    "x": Sign(46, "M0 0Q13 0 42 -58Q22 -51 4 -58Q33 0 46 0"),
    "w": Sign(44, "M0 0H44M3 -51C5 -13 39 -13 41 -51"),
    "y": Sign(
        20,
        "M0 -8V-28A15 15 0 1 1 0.1 -28V-8Q0 0 8 0H20",
        True,
        clear=12,
        peak=0,
    ),
    "h": Sign(38, "M0 0H38M19 -22A12.5 12.5 0 1 1 19.1 -22"),
}
RIPPLES = {
    "e": Sign(34, "M0 0C10 0 8 -26 17 -26S24 0 34 0", clear=6),
    "i": Sign(30, "M0 0H30M10.5 -18L19.5 18"),
    "o": Sign(
        52, "M0 0H8C30 0 48 -8 48 -20C48 -40 12 -40 12 -20C12 -8 30 0 52 0"
    ),
    "u": Sign(34, "M0 0C10 0 8 26 17 26S24 0 34 0", clear=6),
}
# Letters only names have: the home letter, and how many dots go above it.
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
# Marks and digits carry their own margins.
MARKS = {
    ".": Sign(26, "M14 0A2 2 0 1 1 14.1 0"),
    ",": Sign(24, "M15 -2Q18 10 9 18"),
    "?": Sign(26, "M14 -17A2 2 0 1 1 14.1 -17M14 21A2 2 0 1 1 14.1 21"),
    "!": Sign(26, "M14 -28V6M14 21A2 2 0 1 1 14.1 21"),
    "0": Sign(47, "M23 -32C0 -32 0 32 23 32S46 -32 23 -32"),
    "1": Sign(43, "M7 -18L23 -32V32M8 32H38"),
    "2": Sign(47, "M5 -15C5 -38 41 -38 41 -16Q41 -3 5 32H41"),
    "3": Sign(46, "M5 -32H40L17 -6C50 -10 48 45 5 29"),
    "4": Sign(49, "M35 32V-32L5 12H44"),
    "5": Sign(48, "M40 -32H9L7 -5C54 -19 54 44 5 29"),
    "6": Sign(46, "M35 -32Q5 -20 5 14C5 38 41 38 41 14S5 -10 5 14"),
    "7": Sign(46, "M5 -32H41L14 32M12 0H38"),
    "8": Sign(
        46,
        "M23 -2C1 -2 1 -32 23 -32S45 -2 23 -2C-1 -2 -1 32 23 32S47 -2 23 -2",
    ),
    "9": Sign(46, "M11 32Q41 20 41 -14C41 -38 5 -38 5 -14S41 10 41 -14"),
}


@dataclass(frozen=True)
class Piece:
    """A letter as it stands in a word.

    `kind` is up, down, vowel, lead, tail, name or mark. `after` says how the
    letter before it ended: on the line (""), upright above it ("u") or
    upright below it ("d").
    """

    letter: str
    kind: str
    after: str = ""

    @property
    def sign(self) -> Sign:
        letter = self.letter.lower()
        if self.kind in ("lead", "tail"):
            width = LEAD if self.kind == "lead" else TAIL

            return Sign(width, f"M0 0H{width}")
        if letter == " ":
            return Sign(GAP, "")
        if self.kind == "mark":
            return MARKS[letter]
        if letter == "a":
            return Sign(26, "M0 0H26M13 -20H13.1")
        if letter in RIPPLES:
            return RIPPLES[letter]

        return CONSONANTS[FOREIGN.get(letter, (letter, 0))[0]]

    @property
    def ends(self) -> str:
        if not self.sign.upright_out:
            return ""

        return "d" if self.kind == "down" else "u"


def pieces(text: str) -> list[Piece]:
    """The words, digits and marks of a text, from left to right.

    Raises ValueError for anything the script cannot write.
    """
    found = []
    for token in re.findall(r"[A-Za-z]+|.", text, re.DOTALL):
        if token.isalpha() and token.isascii():
            found += _word(token)
        elif token == " " or token in MARKS:
            found.append(Piece(token, "mark"))
        else:
            raise ValueError(f"the script has no sign for {token!r}")

    return found


def _word(text: str) -> list[Piece]:
    word, letters = classify(text), []
    if word.kind == "name":
        letters = [(c, "name") for c in text]
    elif word.kind == "particle":
        letters = [(text[0], "vowel"), (text[1], "down")]
    elif word.kind == "pronoun":
        letters = [(text[0], "up"), (text[1], "vowel")]
    else:
        for root in word.roots:
            letters += [(root[0], "up"), (root[1], "vowel")]
            letters += [(c, "down") for c in root[2:-1]]
            letters.append((root[-1], "vowel"))

    made = [Piece("", "lead")]
    # Outside names an `a` is silent: the line goes straight on.
    for letter, kind in [*letters, ("", "tail")]:
        if (letter, kind) != ("a", "vowel"):
            made.append(Piece(letter, kind, made[-1].ends))

    return made


def _place(path: str, x: float, flip: int) -> str:
    """Move a path right by x, and mirror it in the line if flip is -1."""
    axes = {"H": "x", "V": "y", "A": "rr__fxy"}
    made, axis, i = [], "", 0
    for token in re.findall(r"[A-Z]|-?\d+(?:\.\d+)?", path):
        if token.isalpha():
            axis, i = axes.get(token, "xy"), 0
            made.append(token)
            continue
        value, kind = float(token), axis[i % len(axis)]
        i += 1
        if kind == "x":
            value += x
        elif kind == "y":
            value *= flip
        elif kind == "f" and flip < 0:
            value = 1 - value
        made.append(f"{value:g}")

    return " ".join(made)


def _dot(x: float, y: float) -> str:
    return f"M{x:g} {y:g}H{x + 0.1:g}"


def outline(piece: Piece) -> tuple[str, float]:
    """The pen's path for one piece, with its join, and how far it moves."""
    sign, side = piece.sign, -1 if piece.kind == "down" else 1
    last = {"": 0, "u": 1, "d": -1}[piece.after]
    near, x = -BEND * side, 0
    if sign.upright_in and not last:
        x = sign.clear + BEND
        join = f"M0 0H{sign.clear}Q{x} 0 {x} {near}"
    elif sign.upright_in and last == side:
        x = sign.clear + TURN
        join = f"M0 {near}C0 {3 * side} {x} {3 * side} {x} {near}"
    elif sign.upright_in:
        join = f"M0 {-near}V{near}"
    elif last:
        x = BEND + sign.clear
        join = f"M0 {-BEND * last}Q0 0 {BEND} 0H{x}"
    else:
        join = ""

    parts = [join, _place(sign.path, x, side)]
    if piece.kind == "name":
        middle = x + (sign.width / 2 if sign.peak is None else sign.peak)
        dots = FOREIGN.get(piece.letter.lower(), ("", 0))[1]
        parts += [
            _dot(middle + (k - (dots - 1) / 2) * 18, -HEIGHT - 16)
            for k in range(dots)
        ]
        if piece.letter.isupper():
            parts.append(_dot(middle, 38))

    return " ".join(p for p in parts if p), x + sign.width


def trace(text: str) -> tuple[list[tuple[Piece, str]], float]:
    """Each piece of a line with its path in place, and the line's width."""
    x, traced = 0.0, []
    for piece in pieces(text):
        path, width = outline(piece)
        traced.append((piece, _place(path, x, 1)))
        x += width

    return traced, x


def draw(text: str, weight: float = WEIGHT, slant: float = 0) -> str:
    """One line of text as an SVG."""
    traced, width = trace(text)
    path = " ".join(p for _, p in traced if p)
    top = HEIGHT + 24
    edge = 12 + top * math.tan(math.radians(slant))

    return (
        '<svg xmlns="http://www.w3.org/2000/svg" '
        f'viewBox="{-edge:g} {-top} {width + 2 * edge:g} {2 * top}">'
        f'<path d="{path}" transform="skewX({-slant:g})" fill="none" '
        f'stroke="currentColor" stroke-width="{weight:g}" '
        'stroke-linecap="round" stroke-linejoin="round"/></svg>'
    )


if __name__ == "__main__":
    Path(sys.argv[2]).write_text(draw(sys.argv[1]))
