#!/usr/bin/env python3
"""Lunya — a writing system for Nulsa (Neon, Round 1).

Python standard library only.
Exposes draw(text: str) -> str returning a complete SVG of one line of text,
black on white, letters ~100 units tall overall, viewBox set, no <text> or fonts.

CLI: python 02-neon.py "or marko we parta." out.svg
"""

from __future__ import annotations

import re
import sys

# Nulsa phonotactics (mirrors src/conlang/words.py)
ONSETS = set("ptkmnslrf")
PRONOUNS = set("wyhx")
VOWELS = set("aeiou")
CODAS = set("rsmlnxk")
CLUSTERS = (
    "mp nt nk ns ny lp lt lk lm ls ly rp rt rk rm rn rs ry sp st sk kw".split()
)
MEDIALS = sorted(list("ptkmnslrfhwyx") + CLUSTERS, key=len, reverse=True)
_MEDIAL_RE = "|".join(MEDIALS)
_ROOT_RE = re.compile(f"([ptkmnslrf])([aeiou])({_MEDIAL_RE})([aeiou])")
_WORD_RE = re.compile(
    f"^(?:[ptkmnslrf][aeiou](?:{_MEDIAL_RE})[aeiou])"
    f"(?:n[ptkmnslrf][aeiou](?:{_MEDIAL_RE})[aeiou])*$"
)
_PARTICLE_RE = re.compile(r"^([aeiou])([rsmlnxk])$")
_PRONOUN_RE = re.compile(r"^([wyhx])([aeiou])$")
_NAME_RE = re.compile(r"^[A-Z][A-Za-z]*$")

# Non-Nulsa Latin letters used in foreign names:
#   Voicing over-dot:  p->b, t->d, k->g, f->v, s->z, x->j
#   Orthographic under-dot: s->c, k->q
EXTRA_LETTERS: dict[str, tuple[str, str]] = {
    "b": ("p", "top"),
    "d": ("t", "top"),
    "g": ("k", "top"),
    "v": ("f", "top"),
    "z": ("s", "top"),
    "j": ("x", "top"),
    "c": ("s", "bot"),
    "q": ("k", "bot"),
}

STROKE = 5.4

# Vertical metrics on a 100-unit em-box (y = 0 at top, y = 100 at bottom):
#   Lens sky:       5..19
#   Ascender top:   14
#   Body top:       30
#   Midline:        54
#   Baseline:       78
#   Descender low:  94


def _glyph_consonant(ch: str) -> tuple[float, list[str], float, float, bool]:
    """Return (advance, svg_paths, top_dot_x, top_dot_y, is_ascender)."""
    if ch == "p":
        # Descender: plunging pillar beneath a wide gull-wing canopy
        return (
            35.0,
            [
                "M 18 32 C 16 51 13 72 11 88 C 10 92 8 94 6 93",
                "M 4 41 C 11 29 24 29 32 40",
            ],
            18.0,
            19.0,
            False,
        )
    if ch == "t":
        # Ascender: tall curved reed-spire cradled across its lower body by an open wave-wing
        return (
            32.0,
            [
                "M 11 22 C 15 15 21 14 22 19 C 19 36 16 56 15 78",
                "M 6 64 C 13 56 21 55 28 61",
            ],
            18.0,
            6.0,
            True,
        )
    if ch == "k":
        # Core: peaked sweeping blade plunging down-right, braced from lower-left by a crescent strut
        return (
            34.0,
            [
                "M 6 44 C 10 33 16 29 20 32 C 24 44 27 61 30 78",
                "M 6 76 C 10 67 16 59 23 53",
            ],
            18.0,
            19.0,
            False,
        )
    if ch == "m":
        # Core, wide: broad domed river-canopy with floating nested inner crescent-wave
        return (
            42.0,
            [
                "M 4 74 C 7 38 18 28 27 31 C 35 35 38 54 38 77",
                "M 13 64 C 19 54 26 54 31 63",
            ],
            21.0,
            19.0,
            False,
        )
    if ch == "n":
        # Core, slender: right-spined bowed crescent opening left, settling into a baseline foot
        return (
            27.0,
            [
                "M 6 34 C 16 33 22 42 21 56 C 20 67 19 75 17 77 C 13 78 9 77 6 74",
            ],
            15.0,
            19.0,
            False,
        )
    if ch == "f":
        # Ascender: twin billowing parallel wind-sails
        return (
            33.0,
            [
                "M 6 29 C 14 14 25 15 30 39",
                "M 5 55 C 14 42 23 44 28 78",
            ],
            18.0,
            6.0,
            True,
        )
    if ch == "s":
        # Core: sweeping lower-left crescent keel gliding right on baseline + crisp interior drop
        return (
            34.0,
            [
                "M 19 31 C 8 39 5 55 9 69 C 12 77 21 79 31 73",
                "M 21 38 C 24 46 26 52 28 58",
            ],
            19.0,
            19.0,
            False,
        )
    if ch == "l":
        # Ascender: tall soaring willow-spire with delicate upper arch + lifted sweeping right tail
        return (
            33.0,
            [
                "M 10 24 C 14 16 20 14 21 19 C 16 36 12 57 13 72 C 14 79 21 78 30 67",
            ],
            18.0,
            6.0,
            True,
        )
    if ch == "r":
        # Descender: left-bellying crescent curving right-down deep below waterline
        return (
            30.0,
            [
                "M 25 36 C 22 29 13 29 9 38 C 6 48 10 61 17 74 C 21 82 24 89 26 94",
            ],
            17.0,
            19.0,
            False,
        )
    if ch == "w":
        # Pronoun onset (compact, airy): single-stroke horizontal river-ripple
        return (
            37.0,
            [
                "M 3 56 C 7 40 13 39 17 53 C 21 67 25 76 29 75 C 33 74 35 62 36 51",
            ],
            18.0,
            27.0,
            False,
        )
    if ch == "y":
        # Pronoun onset (slender): rising flame-arch springing from baseline and nodding right
        return (
            28.0,
            [
                "M 6 78 C 9 49 15 32 21 31 C 25 31 26 42 24 53",
            ],
            17.0,
            19.0,
            False,
        )
    if ch == "h":
        # Pronoun onset (topic): poised left reed-stem opening into an upward-soaring right wing
        return (
            32.0,
            [
                "M 11 31 C 10 47 9 63 9 78",
                "M 10 56 C 18 55 25 46 28 32",
            ],
            17.0,
            19.0,
            False,
        )
    if ch == "x":
        # Pronoun onset / joiner coda (descender): sweeping scythe plunging down-left + grounded right petal
        return (
            34.0,
            [
                "M 7 35 C 16 28 26 32 24 45 C 22 57 14 75 7 94",
                "M 19 59 C 26 60 30 67 28 77",
            ],
            18.0,
            19.0,
            False,
        )
    raise ValueError(f"Unknown consonant: {ch!r}")


def _glyph_vowel(ch: str, mode: str = "role") -> tuple[float, list[str]]:
    """Return (advance, svg_paths) for one of the 5 semantic vowels.

    Modes:
      - 'lens': Slot-1 respect crest above onset (a is unmarked / zero width).
      - 'particle': Particle-initial vowel (mid-body).
      - 'role' / 'inline': Word-final role vowel, compound link vowel, or explicit vowel in a name.
    """
    if mode == "lens":
        if ch == "a":
            return (0.0, [])
        if ch == "e":
            return (19.0, ["M 2 18 C 8 18 12 10 16 6 C 17 5 18 5 19 6"])
        if ch == "i":
            return (19.0, ["M 4 17 C 4 12 7 8 10 5", "M 12 19 C 12 14 15 10 18 7"])
        if ch == "o":
            return (19.0, ["M 4 13 C 5 19 12 20 16 14 C 18 10 16 6 12 6"])
        if ch == "u":
            return (20.0, ["M 4 6 C 4 13 7 18 13 18 L 19 18"])

    if mode == "particle":
        if ch == "a":
            return (26.0, ["M 3 58 C 9 49 18 49 24 58"])
        if ch == "e":
            return (24.0, ["M 3 68 C 9 67 14 53 19 40 C 20 38 22 37 24 38"])
        if ch == "i":
            return (23.0, ["M 5 62 C 5 52 8 43 13 37", "M 13 68 C 13 58 16 49 21 43"])
        if ch == "o":
            return (25.0, ["M 5 55 C 5 66 13 70 20 62 C 24 56 23 44 16 41"])
        if ch == "u":
            return (27.0, ["M 5 39 C 5 52 8 63 14 66 C 18 67 22 67 26 67"])

    # 'role' or 'inline'
    if ch == "a":
        return (27.0, ["M 3 77 C 9 68 19 68 25 77"])
    if ch == "e":
        return (24.0, ["M 3 77 C 9 76 14 62 19 49 C 20 47 22 46 24 47"])
    if ch == "i":
        return (23.0, ["M 5 71 C 5 61 8 52 13 46", "M 13 77 C 13 67 16 58 21 52"])
    if ch == "o":
        return (25.0, ["M 5 63 C 5 75 13 79 20 71 C 24 65 23 53 16 50"])
    if ch == "u":
        return (27.0, ["M 5 48 C 5 61 8 72 14 75 C 18 77 22 77 26 76"])

    raise ValueError(f"Unknown vowel: {ch!r}")


def _glyph_seam() -> tuple[float, list[str]]:
    """Compound seam -n-: low under-bridge dipping softly below baseline with a rising center drop."""
    return (
        22.0,
        [
            "M 0 77 C 7 88 15 88 22 77",
            "M 11 84 L 11 74",
        ],
    )


def _glyph_punct(ch: str) -> tuple[float, list[str], list[tuple[float, float, float]]]:
    if ch == ".":
        return (16.0, [], [(8.0, 75.0, 4.0)])
    if ch == ",":
        return (16.0, ["M 9 71 C 10 80 8 87 4 92"], [(9.0, 71.0, 3.1)])
    if ch == "?":
        return (24.0, ["M 5 37 C 8 23 18 17 21 28 C 23 38 14 49 12 59"], [(12.0, 75.0, 3.8)])
    if ch == "!":
        return (16.0, ["M 10 19 C 9 35 8 49 8 60"], [(8.0, 75.0, 3.8)])
    if ch == ":":
        return (16.0, [], [(8.0, 46.0, 3.6), (8.0, 74.0, 3.6)])
    if ch == ";":
        return (16.0, ["M 9 71 C 10 80 8 87 4 92"], [(8.0, 46.0, 3.4), (9.0, 71.0, 3.1)])
    if ch in "-–—":
        return (22.0, ["M 3 55 C 9 56 13 56 19 55"], [])
    if ch == "(":
        return (18.0, ["M 14 24 C 6 38 6 66 14 82"], [])
    if ch == ")":
        return (18.0, ["M 4 24 C 12 38 12 66 4 82"], [])
    if ch in "\"'":
        return (14.0, ["M 6 20 C 5 26 5 30 6 34"], [])
    return (14.0, [], [])


def _glyph_digit(ch: str) -> tuple[float, list[str]]:
    digits = {
        "0": (27.0, ["M 15 30 C 5 30 4 47 5 58 C 6 73 11 78 15 78 C 22 78 24 63 23 49 C 22 35 19 30 15 30"]),
        "1": (20.0, ["M 7 40 C 10 36 13 33 15 30 C 14 47 13 63 12 78"]),
        "2": (27.0, ["M 6 41 C 11 28 22 27 23 38 C 24 49 13 63 5 78 C 12 78 19 78 24 77"]),
        "3": (27.0, ["M 6 36 C 12 28 22 29 23 39 C 23 48 16 53 11 54 C 19 56 24 62 22 71 C 20 78 11 80 5 75"]),
        "4": (27.0, ["M 20 78 L 20 30 C 15 41 10 52 5 61 L 25 61"]),
        "5": (27.0, ["M 23 30 C 17 30 12 30 8 30 L 6 52 C 13 47 22 50 23 61 C 24 72 17 78 10 78 C 7 78 5 77 4 75"]),
        "6": (27.0, ["M 21 32 C 11 36 5 48 5 63 C 5 75 10 78 15 78 C 21 78 24 72 23 62 C 22 53 16 50 11 52 C 7 54 5 58 5 63"]),
        "7": (26.0, ["M 5 30 C 12 30 18 30 23 30 C 18 46 13 63 10 78"]),
        "8": (27.0, ["M 14 53 C 7 49 6 41 7 36 C 8 30 13 29 17 30 C 21 31 23 37 22 43 C 20 49 15 52 11 55 C 6 59 4 66 5 71 C 7 77 12 78 16 78 C 21 78 24 73 23 65 C 22 58 18 55 14 53"]),
        "9": (27.0, ["M 22 47 C 22 35 18 30 13 30 C 7 30 4 37 5 46 C 6 54 11 57 16 56 C 20 55 22 51 22 47 C 21 61 15 72 7 78"]),
    }
    return digits[ch]


def _translate_path(
    d: str, dx: float, dy: float = 0.0, sx: float = 1.0, sy: float = 1.0
) -> str:
    tokens = re.findall(r"[A-Za-z]|-?\d+(?:\.\d+)?", d)
    out: list[str] = []
    i = 0
    while i < len(tokens):
        if tokens[i].isalpha():
            out.append(tokens[i])
            i += 1
        else:
            x = float(tokens[i]) * sx + dx
            y = float(tokens[i + 1]) * sy + dy
            out.append(f"{x:.1f} {y:.1f}")
            i += 2
    return " ".join(out)


def layout_line(
    text: str,
) -> tuple[float, list[str], list[tuple[float, float, float]]]:
    """Lay out one line of Nulsa text into SVG paths and filled dot circles."""
    paths: list[str] = []
    circles: list[tuple[float, float, float]] = []
    x = 24.0

    tokens = re.findall(r"[A-Za-z]+|\d+|[^\sA-Za-z0-9]|\s+", text)
    for tok in tokens:
        if tok.isspace():
            x += 34.0
            continue

        if tok.isdigit():
            for ch in tok:
                w, ps = _glyph_digit(ch)
                for p in ps:
                    paths.append(_translate_path(p, x))
                x += w + 5.0
            continue

        if not tok.isalpha():
            for ch in tok:
                if ch in ".,?!;:" and x > 28.0:
                    x += 5.0
                w, ps, cs = _glyph_punct(ch)
                for p in ps:
                    paths.append(_translate_path(p, x))
                for cx, cy, r in cs:
                    circles.append((x + cx, cy, r))
                x += w + 4.0
            continue

        # 1. Name (capitalized, explicit inline vowels, river-cradle under-cartouche)
        if _NAME_RE.fullmatch(tok):
            name_start = x + 2.0
            x += 8.0
            descender_breaks: list[tuple[float, float]] = []
            for idx, ch in enumerate(tok):
                if idx > 0 and ch.isupper():
                    paths.append(_translate_path("M 0 11 L 4 18", x))
                low = ch.lower()
                if low in VOWELS:
                    w, ps = _glyph_vowel(low, "inline")
                    for p in ps:
                        paths.append(_translate_path(p, x))
                    x += w + 4.0
                elif low in EXTRA_LETTERS:
                    base, dpos = EXTRA_LETTERS[low]
                    w, ps, dtx, dty, _ = _glyph_consonant(base)
                    for p in ps:
                        paths.append(_translate_path(p, x))
                    if dpos == "top":
                        circles.append((x + dtx, dty, 3.1))
                    else:
                        circles.append((x + w * 0.5, 90.0, 3.1))
                        descender_breaks.append((x + w * 0.5 - 10.0, x + w * 0.5 + 10.0))
                    if base in "prx":
                        descender_breaks.append((x + 1.0, x + w - 1.0))
                    x += w + 4.0
                else:
                    w, ps, _, _, _ = _glyph_consonant(low)
                    for p in ps:
                        paths.append(_translate_path(p, x))
                    if low in "prx":
                        descender_breaks.append((x + 1.0, x + w - 1.0))
                    x += w + 4.0
            name_end = x + 4.0
            rail_y = 90.0
            paths.append(
                f"M {name_start - 5:.1f} {rail_y - 6:.1f} "
                f"C {name_start - 3:.1f} {rail_y:.1f} {name_start:.1f} {rail_y:.1f} "
                f"{name_start + 5:.1f} {rail_y:.1f}"
            )
            paths.append(
                f"M {name_end - 5:.1f} {rail_y:.1f} "
                f"C {name_end:.1f} {rail_y:.1f} {name_end + 3:.1f} {rail_y:.1f} "
                f"{name_end + 5:.1f} {rail_y - 6:.1f}"
            )
            cur = name_start + 5.0
            for b0, b1 in sorted(descender_breaks):
                if b0 > cur + 4.0:
                    paths.append(f"M {cur:.1f} {rail_y:.1f} L {b0:.1f} {rail_y:.1f}")
                cur = max(cur, b1)
            if name_end - 5.0 > cur + 2.0:
                paths.append(f"M {cur:.1f} {rail_y:.1f} L {name_end - 5:.1f} {rail_y:.1f}")
            x = name_end + 8.0
            continue

        # 2. Particle (V C)
        m_part = _PARTICLE_RE.fullmatch(tok)
        if m_part:
            v, c = m_part.groups()
            vw, vps = _glyph_vowel(v, "particle")
            for p in vps:
                paths.append(_translate_path(p, x))
            x += vw + 3.0
            cw, cps, _, _, _ = _glyph_consonant(c)
            for p in cps:
                paths.append(_translate_path(p, x))
            x += cw
            continue

        # 3. Pronoun (P V)
        m_pron = _PRONOUN_RE.fullmatch(tok)
        if m_pron:
            c, v = m_pron.groups()
            cw, cps, _, _, _ = _glyph_consonant(c)
            for p in cps:
                paths.append(_translate_path(p, x))
            x += cw + 3.0
            vw, vps = _glyph_vowel(v, "role")
            for p in vps:
                paths.append(_translate_path(p, x))
            x += vw
            continue

        # 4. Content root or compound (C V1 M V2 [n C V1 M V2]*)
        if _WORD_RE.fullmatch(tok):
            rest = tok
            first_root = True
            while rest:
                if not first_root:
                    rest = rest[1:]
                    sw, sps = _glyph_seam()
                    for p in sps:
                        paths.append(_translate_path(p, x - 2.0))
                    x += sw - 2.0
                rm = _ROOT_RE.match(rest)
                assert rm is not None
                c, v1, med, v2 = rm.groups()
                rest = rest[rm.end():]
                first_root = False

                cw, cps, _, _, c_asc = _glyph_consonant(c)
                m_asc = med[0] in "tlf"
                for p in cps:
                    paths.append(_translate_path(p, x))
                onset_start = x
                onset_end = x + cw

                if v1 != "a":
                    lw, lps = _glyph_vowel(v1, "lens")
                    if c_asc:
                        lens_x = onset_end + 1.0
                    else:
                        lens_x = onset_start + (cw - lw) * 0.5 + 3.0
                    for p in lps:
                        paths.append(_translate_path(p, lens_x))

                if v1 != "a" and c_asc and m_asc:
                    x = onset_end + 21.0
                elif v1 != "a" and c_asc:
                    x = onset_end + 13.0
                else:
                    x = onset_end + 7.0

                if len(med) == 2:
                    c1, c2 = med[0], med[1]
                    w1, ps1, _, _, _ = _glyph_consonant(c1)
                    for p in ps1:
                        paths.append(_translate_path(p, x, sx=0.88))
                    x += w1 * 0.88 + 3.0
                    w2, ps2, _, _, _ = _glyph_consonant(c2)
                    for p in ps2:
                        paths.append(_translate_path(p, x))
                    x += w2
                else:
                    w1, ps1, _, _, _ = _glyph_consonant(med)
                    for p in ps1:
                        paths.append(_translate_path(p, x))
                    x += w1

                x += 4.0
                vw, vps = _glyph_vowel(v2, "role")
                for p in vps:
                    paths.append(_translate_path(p, x))
                x += vw
            continue

        # Fallback for arbitrary lowercase alphabetic strings: letter-by-letter inline
        for ch in tok.lower():
            if ch in VOWELS:
                w, ps = _glyph_vowel(ch, "inline")
                for p in ps:
                    paths.append(_translate_path(p, x))
                x += w + 4.0
            elif ch in EXTRA_LETTERS:
                base, dpos = EXTRA_LETTERS[ch]
                w, ps, dtx, dty, _ = _glyph_consonant(base)
                for p in ps:
                    paths.append(_translate_path(p, x))
                circles.append(
                    (x + (dtx if dpos == "top" else w * 0.5), dty if dpos == "top" else 90.0, 3.1)
                )
                x += w + 4.0
            else:
                w, ps, _, _, _ = _glyph_consonant(ch)
                for p in ps:
                    paths.append(_translate_path(p, x))
                x += w + 4.0

    return (max(x + 24.0, 48.0), paths, circles)


def draw(text: str) -> str:
    """Render one line of Nulsa text as a standalone black-on-white SVG."""
    width, paths, circles = layout_line(text)
    height = 100.0
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'viewBox="0 0 {width:.1f} {height:.1f}" '
        f'width="{width:.1f}" height="{height:.1f}">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        f'<g fill="none" stroke="#000000" stroke-width="{STROKE}" '
        f'stroke-linecap="round" stroke-linejoin="round">',
    ]
    for d in paths:
        parts.append(f'<path d="{d}"/>')
    parts.append("</g>")
    if circles:
        parts.append('<g fill="#000000" stroke="none">')
        for cx, cy, r in circles:
            parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}"/>')
        parts.append("</g>")
    parts.append("</svg>")
    return "\n".join(parts)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(f"Usage: python {sys.argv[0]} \"<text>\" <out.svg>", file=sys.stderr)
        sys.exit(2)
    svg = draw(sys.argv[1])
    with open(sys.argv[2], "w", encoding="utf-8") as fh:
        fh.write(svg)
