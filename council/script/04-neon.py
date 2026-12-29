#!/usr/bin/env python3
"""Round 2 — Neon's typographic overhaul of 03-draft.py on the shoreline frame.

Same draw(text, weight=..., H=..., slant=..., space=..., hair=...) interface as 03-draft.py.
Python standard library only.

CLI: python 04-neon.py "or marko we parta." out.svg
     python 04-neon.py --verify   (proves bijectivity across all legal roots, particles & pronouns)
"""

import re
import sys

B = 9


def shapes(H=58):
    """Consonant shapes above the shoreline (y = 0..-H).

    Returns dict[char] -> (width, body_path, start_kind, end_kind, extra_lifted_paths)
      'v': enters/exits vertically at (x, -B), plunging straight across the waterline on unmarked 'a'
      'h': enters/exits horizontally at (x, 0), gliding cleanly along the shoreline
    """
    return {
        # t: crisp forward-leaning concave reed-spire with opened apex (h->v, replaces retraced needle)
        "t": (
            24,
            f"M0 0 C10 -4 16 -24 23 {-H} C24 -38 24 -22 24 {-B}",
            "h",
            "v",
            "",
        ),
        # f: sinuous wind-bent reed arch crossed by an asymmetric rising wind-wing (h->h, replaces '||')
        "f": (
            29,
            f"M0 0 C11 -2 6 -38 15.5 {-H} C25 {-H} 19 -26 29 0",
            "h",
            "h",
            f"M2 -22 C11 -27 19 -36 27 -46",
        ),
        # p: sculpted architectural portal arch (v->v, tightened from 38 to 29 with organic tension)
        "p": (
            29,
            f"M0 {-B} C-1 -34 1 {-H} 14.5 {-H} C28 {-H} 30 -34 29 {-B}",
            "v",
            "v",
            "",
        ),
        # k: sweeping concave sail with opened apex (v->h, clean contrast to t)
        "k": (
            29,
            f"M0 {-B} C0 -22 0 -38 1 {-H} C8 -24 17 -4 29 0",
            "v",
            "h",
            "",
        ),
        # m: broad two-tier rising double-dome with open valley (v->v, replaces Greek Omega)
        "m": (
            39,
            f"M0 {-B} C0 -27 4 -36 10 -36 C14 -36 16 -25 18 -22 "
            f"C20 -25 22 {-H} 29.5 {-H} C36.5 {-H} 39 -35 39 {-B}",
            "v",
            "v",
            "",
        ),
        # n: slender crescent-bitten left crest (h->h, generous open left bay; avoids r, m, s clashes)
        "n": (
            30,
            f"M0 0 C10 -1 16 -13 13 -22 C10 -28 3 -29 4 -41 "
            f"C5 -51 11 {-H} 18 {-H} C25 {-H} 24 -18 30 0",
            "h",
            "h",
            "",
        ),
        # s: forward-curling breaking wave (h->h, tightened with brighter counter)
        "s": (
            34,
            f"M0 0 C15 -2 7 {-H} 23 {-H} C36 {-H} 35 -33 25 -33 "
            f"C15 -33 19 -2 34 0",
            "h",
            "h",
            "",
        ),
        # l: tall luminous teardrop loop (h->h, widened belly for 16 px clarity)
        "l": (
            29,
            f"M0 0 C16 -1 26 -25 25 -43 C24 {-H-2} 5 {-H-2} 4 -43 "
            f"C3 -25 13 -1 29 0",
            "h",
            "h",
            "",
        ),
        # r: flared twin-horned concave saddle (v->v, clear valley above shoreline)
        "r": (
            31,
            f"M0 {-B} C-1 -28 -2 -44 0 {-H} C6 -28 25 -28 31 {-H} "
            f"C33 -44 32 -28 31 {-B}",
            "v",
            "v",
            "",
        ),
        # x: curved-crown calligraphic ribbon-cross (h->h, replaces rigid sharp bowtie)
        "x": (
            31,
            f"M0 0 C6 -1 9 -10 14.5 -24 C19.5 -36 26 -46 27 -52 "
            f"C28 {-H-1} 3 {-H-1} 4 -52 C5 -46 11.5 -36 16.5 -24 C22 -10 25 -1 31 0",
            "h",
            "h",
            "",
        ),
        # w: wide flared crescent moon-boat hovering over shoreline (h->h, replaces Latin U)
        "w": (
            36,
            "M0 0 H36",
            "h",
            "h",
            f"M2 -37 C7 -15 29 -15 34 -37",
        ),
        # y: tapered reed reaching toward a floating crescent canopy (v->v, replaces circuit lollipop)
        "y": (
            28,
            f"M6 {-B} C10 -18 12 -27 14 -34 C16 -27 18 -18 22 {-B}",
            "v",
            "v",
            f"M2 {-H+14} C7 {-H-1} 21 {-H-1} 26 {-H+14}",
        ),
        # h: luminous open crescent moon-arch hovering over shoreline (h->h, sky-mirror of w; replaces floating ring)
        "h": (
            34,
            "M0 0 H34",
            "h",
            "h",
            f"M3 -19 C9 -42 25 -42 31 -19",
        ),
    }


DOT_BIAS = {
    "p": 0.50,
    "t": 0.78,
    "k": 0.25,
    "f": 0.52,
    "s": 0.62,
    "y": 0.50,
}

A = 16
V = {
    "e": (26, f"M0 0 C8 0 7 -{A+2} 13 -{A+2} C19 -{A+2} 18 0 26 0"),
    "u": (26, f"M0 0 C8 0 7 {A+2} 13 {A+2} C19 {A+2} 18 0 26 0"),
    "i": (22, f"M0 0 H22 M12.5 -{A-1} C11.5 -5 10.5 5 9.5 {A-1}"),
    "o": (28, "M0 0 C17 0 23 -6 23 -14 C23 -27 5 -27 5 -14 C5 -6 11 0 28 0"),
}

FOREIGN = {
    "b": ("p", "dot"),
    "d": ("t", "dot"),
    "g": ("k", "dot"),
    "v": ("f", "dot"),
    "z": ("s", "dot"),
    "j": ("y", "dot"),
    "q": ("k", "bar"),
    "c": ("s", "bar"),
}

AX = {"M": "xy", "L": "xy", "H": "x", "V": "y", "C": "xyxyxy", "S": "xyxy", "Q": "xyxy", "A": "rr0fgxy"}


class Pen:
    def __init__(self, sh, H=58, hair=13):
        self.x = 12.0
        self.o = []
        self.end = None
        self.sh = sh
        self.H = H
        self.hair = hair

    def put(self, d, sy=1):
        ax = ""
        i = 0
        for t in re.findall(r"[A-Z]|-?\d+(?:\.\d+)?", d):
            if t.isalpha():
                ax = AX[t]
                i = 0
                self.o.append(t)
                continue
            k = ax[i % len(ax)]
            i += 1
            v = float(t)
            if k == "x":
                v += self.x
            if k == "y":
                v *= sy
            if k == "g" and sy < 0:
                v = 1 - v
            self.o.append(f"{v:.5g}")

    def flat(self, w):
        self.tohoriz()
        self.put(f"M0 0 H{w}")
        self.x += w

    def tohoriz(self):
        if self.end and self.end[0] == "v":
            y = -B * self.end[1]
            self.o.append(f"M{self.x:.5g} {y} Q{self.x:.5g} 0 {self.x+B:.5g} 0")
            self.x += B
        self.end = ("h", 0)

    def cons(self, c, side):
        w, d, a, b, ex = self.sh[c]
        off = 6 if c == "y" else 0
        if a == "v":
            if self.end is None or self.end[0] == "h":
                self.o.append(f"M{self.x:.5g} 0 Q{self.x+B:.5g} 0 {self.x+B:.5g} {-B*side}")
                self.x += B
            elif self.end[1] == side:
                h = self.hair + (4 if c == "y" else 0)
                self.o.append(
                    f"M{self.x:.5g} {-B*side} C{self.x:.5g} {2*side} "
                    f"{self.x+h:.5g} {2*side} {self.x+h:.5g} {-B*side}"
                )
                self.x += h
            else:
                self.o.append(f"M{self.x:.5g} {-B*self.end[1]} V{-B*side}")
            self.x -= off
        else:
            self.tohoriz()
        self.put(d, side)
        if ex:
            self.put(ex, side)
        self.x += w - off
        self.end = (b, side)

    def vowel(self, v):
        self.tohoriz()
        w, d = V[v]
        self.put(d)
        self.x += w

    def dot(self, x, y):
        self.o.append(f"M{x:.5g} {y-0.8:.5g} V{y+0.8:.5g}")

    def bar(self, x, y, half=8):
        self.o.append(f"M{x-half:.5g} {y:.5g} H{x+half:.5g}")

    def digit(self, ch):
        H = self.H
        digs = {
            "0": (26, f"M13 {-H+4} C3 {-H+4} 2 -26 3 -14 C4 -1 9 0 13 0 C20 0 24 -14 23 -28 C22 -44 19 {-H+4} 13 {-H+4}"),
            "1": (18, f"M5 {-H+14} L12 {-H+4} V0"),
            "2": (26, f"M4 {-H+16} C9 {-H+2} 21 {-H+2} 22 {-H+14} C23 -26 11 -14 4 0 H23"),
            "3": (26, f"M4 {-H+12} C10 {-H+3} 21 {-H+4} 22 {-H+14} C22 -30 14 -26 10 -25 C18 -23 23 -16 21 -7 C19 1 10 2 4 -4"),
            "4": (26, f"M19 0 V{-H+4} L3 -18 H24"),
            "5": (26, f"M22 {-H+4} H6 L5 -28 C12 -33 21 -30 22 -18 C23 -5 16 1 9 0 C6 0 4 -2 3 -4"),
            "6": (26, f"M20 {-H+6} C10 {-H+10} 4 -36 4 -16 C4 -4 9 0 14 0 C20 0 23 -7 22 -17 C21 -26 15 -29 10 -27 C6 -25 4 -21 4 -16"),
            "7": (24, f"M3 {-H+4} H22 L9 0"),
            "8": (26, f"M13 -27 C6 -31 5 -40 6 -46 C7 {-H+4} 12 {-H+3} 16 {-H+4} C20 {-H+5} 22 -44 21 -38 C19 -31 14 -28 10 -25 C5 -21 3 -13 4 -7 C6 0 11 1 15 0 C20 0 23 -6 22 -14 C21 -21 17 -25 13 -27"),
            "9": (26, f"M21 -33 C21 -46 17 {-H+4} 12 {-H+4} C6 {-H+4} 3 -44 4 -34 C5 -26 10 -23 15 -24 C19 -25 21 -29 21 -33 C20 -18 14 -6 6 0"),
        }
        w, d = digs[ch]
        self.put(d, 1)
        self.x += w + 6


ON = "[ptkmnslrf]"
RT = re.compile(
    f"({ON})([aeiou])(mp|n[tksy]|l[ptkmsy]|r[ptkmnsy]|s[ptk]|kw|[ptkmnslrfhwyx])([aeiou])(?=n{ON}|$)"
)


def word(p, t, lead=5, tail=6):
    p.end = None
    p.flat(lead)
    if t[0].isupper():
        # Name: all above shoreline; downward prow-tick opens each capital, short closing tick ends name
        for ch in t:
            c = ch.lower()
            if ch.isupper():
                p.tohoriz()
                p.o.append(f"M{p.x:.5g} 0 V15")
                p.flat(4)
            x0 = p.x
            if c == "a":
                p.flat(22)
            elif c in V:
                p.vowel(c)
            else:
                h, kind = FOREIGN.get(c, (c, None))
                p.cons(h, 1)
                bias = DOT_BIAS.get(h, 0.5)
                mid = x0 + (p.x - x0) * bias
                if kind == "dot":
                    p.dot(mid, -p.H - 13)
                elif kind == "bar":
                    p.bar(mid, -p.H - 13, 8)
        p.flat(4)
        p.o.append(f"M{p.x:.5g} 0 V9")
        p.flat(tail)
        return
    if len(t) == 2 and t[0] in "aeiou":
        if t[0] != "a":
            p.vowel(t[0])
        p.cons(t[1], -1)
        p.flat(tail)
        return
    if len(t) == 2:
        p.cons(t[0], 1)
        if t[1] != "a":
            p.vowel(t[1])
        p.flat(tail)
        return
    i = 0
    while i < len(t):
        m = RT.match(t, i)
        if not m:
            raise ValueError(t)
        c, v1, md, v2 = m.groups()
        p.cons(c, 1)
        if v1 != "a":
            p.vowel(v1)
        for idx, q in enumerate(md):
            if idx > 0 and p.end and p.end[0] == "h" and p.sh[q][2] == "h":
                p.flat(3)
            p.cons(q, -1)
        if v2 != "a":
            p.vowel(v2)
        i = m.end() + 1
    p.flat(tail)


def encode_events(t):
    """Canonical sequence of visual glyph events drawn for a legal word t.

    Each event is (kind, glyph, side):
      ('C', ch, +1/-1) consonant above (+1) or below (-1)
      ('V', ch, 0)     marked vowel e/i/o/u on shoreline (a is implicit in native words)
      ('CAP', 0, -1)   capital prow-tick in names
      ('FLAT_A', 0, 0) explicit flat 'a' in names
      ('NAME_END',0,-1) closing name tick
      ('F', (base, kind), +1) foreign consonant above with dot or bar
    """
    ev = []
    if t[0].isupper():
        for ch in t:
            c = ch.lower()
            if ch.isupper():
                ev.append(("CAP", 0, -1))
            if c == "a":
                ev.append(("FLAT_A", 0, 0))
            elif c in V:
                ev.append(("V", c, 0))
            elif c in FOREIGN:
                ev.append(("F", FOREIGN[c], 1))
            else:
                ev.append(("C", c, 1))
        ev.append(("NAME_END", 0, -1))
        return tuple(ev)
    if len(t) == 2 and t[0] in "aeiou":
        if t[0] != "a":
            ev.append(("V", t[0], 0))
        ev.append(("C", t[1], -1))
        return tuple(ev)
    if len(t) == 2:
        ev.append(("C", t[0], 1))
        if t[1] != "a":
            ev.append(("V", t[1], 0))
        return tuple(ev)
    i = 0
    while i < len(t):
        m = RT.match(t, i)
        if not m:
            raise ValueError(t)
        c, v1, md, v2 = m.groups()
        ev.append(("C", c, 1))
        if v1 != "a":
            ev.append(("V", v1, 0))
        for q in md:
            ev.append(("C", q, -1))
        if v2 != "a":
            ev.append(("V", v2, 0))
        i = m.end() + 1
    return tuple(ev)


_REV_FOREIGN = {v: k for k, v in FOREIGN.items()}


def decode_events(ev):
    """Reconstruct the exact Latin Nulsa word strictly from visual events."""
    if ev and ev[0][0] == "CAP":
        out = []
        cap = False
        for kind, val, _ in ev:
            if kind == "CAP":
                cap = True
            elif kind == "NAME_END":
                continue
            else:
                if kind == "FLAT_A":
                    ch = "a"
                elif kind in ("V", "C"):
                    ch = val
                else:
                    ch = _REV_FOREIGN[val]
                out.append(ch.upper() if cap else ch)
                cap = False
        return "".join(out)

    # Particle: contains no above-line consonant
    if all(side != 1 for _, _, side in ev):
        if len(ev) == 1:
            return "a" + ev[0][1]
        return ev[0][1] + ev[1][1]

    # Pronoun: contains no below-line consonant
    if all(side != -1 for _, _, side in ev):
        if len(ev) == 1:
            return ev[0][1] + "a"
        return ev[0][1] + ev[1][1]

    # Root or compound: split at each above-line consonant ('C', _, +1)
    roots = []
    i = 0
    while i < len(ev):
        assert ev[i][0] == "C" and ev[i][2] == 1
        c = ev[i][1]
        i += 1
        if i < len(ev) and ev[i][0] == "V":
            v1 = ev[i][1]
            i += 1
        else:
            v1 = "a"
        med = []
        while i < len(ev) and ev[i][0] == "C" and ev[i][2] == -1:
            med.append(ev[i][1])
            i += 1
        if i < len(ev) and ev[i][0] == "V":
            v2 = ev[i][1]
            i += 1
        else:
            v2 = "a"
        roots.append(c + v1 + "".join(med) + v2)
    return "n".join(roots)


def verify_bijectivity():
    """Enumerate every legal root, particle and pronoun plus test lines and prove 1-to-1 round-trip."""
    onsets = "ptkmnslrf"
    vowels = "aeiou"
    clusters = "mp nt nk ns ny lp lt lk lm ls ly rp rt rk rm rn rs ry sp st sk kw".split()
    medials = list("ptkmnslrfhwyx") + clusters
    codas = "rsmlnxk"
    pronouns = "wyhx"

    all_words = []
    for v in vowels:
        for c in codas:
            all_words.append(v + c)
    for p in pronouns:
        for v in vowels:
            all_words.append(p + v)
    for c in onsets:
        for v1 in vowels:
            for m in medials:
                for v2 in vowels:
                    all_words.append(c + v1 + m + v2)

    seen_ev = {}
    seen_svg = {}
    for w in all_words:
        ev = encode_events(w)
        assert decode_events(ev) == w, f"Decode mismatch: {w} -> {decode_events(ev)}"
        assert ev not in seen_ev, f"Event collision: {seen_ev[ev]} vs {w}"
        seen_ev[ev] = w
        svg = draw(w)
        assert svg not in seen_svg, f"SVG collision: {seen_svg[svg]} vs {w}"
        seen_svg[svg] = w

    # Also verify all brief test lines (including compounds and names)
    brief_lines = [
        "or marko we parta.",
        "ir wi ranko palma ye.",
        "ar al parne il karyo sanya.",
        "or rati ux nali palo we parta. or kawontaspi ux ho pila.",
        "kanka kenka kinka konka kunka",
        "parnunkaryunnarpa rakwinmarka talontaya",
        "pala para mana nama masa maxa sasa saxa",
        "or ha. ak ur ha! os xo?",
        "or wo Zhuangzi. or wo Boudica, or wo Quito.",
    ]
    for line in brief_lines:
        svg = draw(line)
        assert "<text" not in svg and "viewBox=" in svg
        for tok in re.findall(r"[A-Za-z]+", line):
            assert decode_events(encode_events(tok)) == tok

    return len(all_words)


def draw(text, weight=6.2, H=58, slant=0, space=18, hair=13):
    p = Pen(shapes(H), H, hair)
    for t in re.findall(r"[A-Za-z]+|\d+|[.?!,]", text):
        if t.isalpha():
            word(p, t)
            p.x += space
            continue
        if t.isdigit():
            for ch in t:
                p.digit(ch)
            p.x += space - 4
            continue
        p.x -= space - 12
        x = p.x
        if t == ".":
            p.dot(x, 0)
        elif t == "?":
            p.dot(x, -14)
            p.dot(x, 14)
        elif t == "!":
            p.o.append(f"M{x:.5g} -26 V26")
        else:
            p.o.append(f"M{x:.5g} 0 Q{x:.5g} 12 {x-6:.5g} 18")
        p.x += 28
    W = p.x + 8
    h = H + 24
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {-h} {W:.0f} {2*h}" '
        f'height="{2*h}" width="{W:.0f}">'
        f'<path transform="skewX({-slant})" d="{" ".join(p.o)}" fill="none" '
        f'stroke="#000" stroke-width="{weight}" stroke-linecap="round" stroke-linejoin="round"/>'
        f"</svg>"
    )


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "--verify":
        n = verify_bijectivity()
        print(f"Verified 1-to-1 bijectivity across all {n} legal roots, particles & pronouns + all brief test lines.")
    else:
        open(sys.argv[2], "w").write(draw(sys.argv[1]))
