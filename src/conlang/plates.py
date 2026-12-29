"""Draw the pictures in docs/script.md, from the same pieces as the font."""

from pathlib import Path

from conlang.script import (
    FOREIGN,
    LEAN,
    Piece,
    outline,
    pieces,
    trace,
)

OUT = Path(__file__).parents[2] / "assets" / "script"
NIGHT, CREAM, SOFT = "#0a1128", "#efe6d2", "#8e9bbd"
HUES = {
    "a": "#f2b45c",
    "e": "#a6d95b",
    "i": "#f08fc4",
    "o": "#5cd0e0",
    "u": "#a596f2",
}
SENSES = {
    "a": "whole",
    "e": "out of",
    "i": "like",
    "o": "of",
    "u": "toward",
}
# Narrow, so that the labels are still readable on a phone.
WIDTH = 640


def stroke(path: str, colour: str, weight: float = 8) -> str:
    return (
        f'<path d="{path}" fill="none" stroke="{colour}" '
        f'stroke-width="{weight:g}" stroke-linecap="round" '
        'stroke-linejoin="round"/>'
    )


def label(text: str, x: float, y: float, size: int = 26) -> str:
    return (
        f'<text x="{x:g}" y="{y:g}" fill="{SOFT}" font-size="{size}" '
        f'font-family="system-ui, sans-serif" text-anchor="middle">{text}'
        "</text>"
    )


def line(
    text: str,
    x: float,
    y: float,
    scale: float,
    lean: float = 0,
    hue: bool = False,
) -> str:
    """A line of script. Marked vowels take their colour if hue is set."""
    drawn = []
    for piece, path in trace(text)[0]:
        colour = HUES.get(piece.letter.lower(), CREAM) if hue else CREAM
        if path:
            drawn.append(stroke(path, colour))

    return (
        f'<g transform="translate({x:g} {y:g}) scale({scale:g}) '
        f'skewX({-lean:g})">{"".join(drawn)}</g>'
    )


def sheet(height: float, body: str, title: str) -> str:
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" role="img" '
        f'viewBox="0 0 {WIDTH} {height:g}"><title>{title}</title>'
        f'<rect width="{WIDTH}" height="{height:g}" rx="16" fill="{NIGHT}"/>'
        f"{body}</svg>\n"
    )


def cell(letter: str, kind: str, colour: str) -> str:
    """One letter on a short stretch of line, centred on zero."""
    x, drawn = 0.0, []
    piece = Piece(letter, kind)
    for step in (Piece("", "lead"), piece, Piece("", "tail", piece.ends)):
        path, width = outline(step)
        drawn.append(
            f'<g transform="translate({x:g} 0)">{stroke(path, colour)}</g>'
        )
        x += width

    return f'<g transform="translate({-x / 2:g} 0)">{"".join(drawn)}</g>'


def consonants() -> str:
    order = "ptkmnfslrxwyh"
    body = []
    for i, c in enumerate(order):
        row, column = divmod(i, 5)
        x = 64 + 128 * column
        y = 90 + 190 * row
        body.append(
            f'<g transform="translate({x} {y})">'
            f'<g opacity=".28">{cell(c, "down", CREAM)}</g>'
            f"{cell(c, 'up', CREAM)}{label(c, 0, 96)}</g>"
        )

    return sheet(590, "".join(body), "The thirteen consonants")


def vowels() -> str:
    body = []
    for i, (c, sense) in enumerate(SENSES.items()):
        kind = "tail" if c == "a" else "vowel"
        shown = cell("" if c == "a" else c, kind, HUES[c])
        body.append(
            f'<g transform="translate({64 + 128 * i} 70)">'
            f"{shown}{label(c, 0, 66)}{label(sense, 0, 96, 23)}</g>"
        )

    return sheet(190, "".join(body), "The five vowels")


def words(rows: list[tuple[str, str]], title: str) -> str:
    """Pairs of a word and what to say about it, one to a row."""
    body = []
    for i, (word, note) in enumerate(rows):
        y = 85 + 204 * i
        body.append(line(word, 32, y, 0.95, hue=True))
        body.append(
            f'<text x="32" y="{y + 92}" fill="{SOFT}" font-size="26" '
            f'font-family="system-ui, sans-serif"><tspan fill="{CREAM}">'
            f"{word}</tspan>, {note}</text>"
        )

    return sheet(204 * len(rows) + 25, "".join(body), title)


def foreign() -> str:
    body = [
        f'<g transform="translate({80 + 160 * (i % 4)} '
        f'{100 + 165 * (i // 4)})">'
        f"{cell(c, 'name', CREAM)}{label(c, 0, 48)}</g>"
        for i, c in enumerate(FOREIGN)
    ]

    return sheet(340, "".join(body), "Letters that only names use")


def verse(rows: list[str], lean: float, title: str) -> str:
    body = [
        line(row, 28, 68 + 94 * i, 0.58, lean) for i, row in enumerate(rows)
    ]

    return sheet(94 * len(rows) + 36, "".join(body), title)


def icon(radius: float = 12) -> str:
    """The first two letters of nulsa. The whole word is too fine at 16 px."""
    lead, n, u = pieces("nulsa")[:3]
    x, drawn = 0.0, []
    for step in (lead, n, u, Piece("", "tail", u.ends)):
        path, width = outline(step)
        shown = stroke(path, HUES.get(step.letter, CREAM), 12)
        drawn.append(f'<g transform="translate({x:g} 0)">{shown}</g>')
        x += width

    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
        f'<rect width="64" height="64" rx="{radius:g}" fill="{NIGHT}"/>'
        f'<g transform="translate(33.5 32.0) scale(.46) skewX({-LEAN:g}) '
        f'translate({-x / 2:g} 16)">{"".join(drawn)}</g></svg>\n'
    )


def wordmark() -> str:
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-14 -66 230 132">'
        f"{line('nulsa', 0, 0, 1, LEAN, hue=True)}</svg>\n"
    )


NIGHT_RIVER = [
    "or rati ux nali palo we parta.",
    "or kawontaspi ux ho pila.",
    "ur ik pola ho.",
    "ir ek marno kanya we.",
    "ir tano wu sarsi nurpa.",
    "uk or sari kano parta we.",
    "or ak ek rawi kalye",
    "nali narto parya.",
]


def plates() -> dict[str, str]:
    return {
        "icon": icon(),
        "wordmark": wordmark(),
        "consonants": consonants(),
        "vowels": vowels(),
        "foreign": foreign(),
        "turns": words(
            [
                ("kanka", "thinks"),
                ("kenka", "by origin"),
                ("kinka", "by form"),
                ("konka", "by substance"),
                ("kunka", "by function"),
            ],
            "One root in five respects",
        ),
        "shapes": words(
            [
                ("marko", "a root: above, then below"),
                ("or", "a particle: consonant below"),
                ("we", "a pronoun: consonant above"),
                ("parnunkarya", "a compound: up again"),
                ("Quito", "a name: consonants above"),
            ],
            "The kinds of word",
        ),
        "night-river": verse(NIGHT_RIVER, LEAN, "Night river, by Neon"),
        "night-river-print": verse(
            NIGHT_RIVER, 0, "Night river, in the upright hand"
        ),
    }


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for name, svg in plates().items():
        (OUT / f"{name}.svg").write_text(svg)


if __name__ == "__main__":
    main()
