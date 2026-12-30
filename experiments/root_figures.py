"""Draw the two figures in docs/roots.md, and work out a learning order."""

import random
import statistics
from collections import Counter
from pathlib import Path

from completeness import RANK, WRITERS, results, table, translations
from root_worth import HERE, LEXICON, parts

from conlang.words import skeleton

ASSETS = Path(__file__).parent.parent / "assets"
BACK, LINE, RIM = "#03071b", "#334163", "#617195"
TEXT, SOFT, AMBER, SEA = "#f1eadc", "#a8b5cb", "#feb354", "#44d4e0"
EVERYDAY = 182
WIDTH, HEIGHT = 880, 400
LEFT, TOP, RIGHT, BOTTOM = 64, 64, 24, 56


def frame(title: str) -> list[str]:
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-label="{title}" '
        'font-family="system-ui, sans-serif" font-size="15">',
        f'<rect width="{WIDTH}" height="{HEIGHT}" fill="{BACK}"/>',
    ]


def text(x: float, y: float, words: str, **more: str) -> str:
    style = {"fill": SOFT} | {k.replace("_", "-"): v for k, v in more.items()}
    extra = " ".join(f'{k}="{v}"' for k, v in style.items())

    return f'<text x="{x:.1f}" y="{y:.1f}" {extra}>{words}</text>'


def grid(level: float, label: str) -> str:
    y = HEIGHT - BOTTOM - level

    return (
        f'<line x1="{LEFT}" x2="{WIDTH - RIGHT}" y1="{y:.1f}" y2="{y:.1f}" '
        f'stroke="{LINE}"/>' + text(LEFT - 10, y + 5, label, text_anchor="end")
    )


def languages() -> str:
    """How many languages have a plain word for each of 1,460 meanings."""
    ours = {
        number
        for row in table(HERE / "concepts.tsv")
        for number in row["concepticon"].split(";")
        if number
    }
    rows = [r for r in table(HERE / "outside.tsv") if r["plain"]]
    every = Counter(int(r["plain"]) for r in rows)
    known = Counter(int(r["plain"]) for r in rows if r["concepticon"] in ours)
    step = (WIDTH - LEFT - RIGHT) / 42
    scale = (HEIGHT - TOP - BOTTOM) / 80
    out = frame("Meanings by the number of languages with a plain word")
    out += [grid(n * scale, str(n)) for n in (0, 20, 40, 60, 80)]
    base = HEIGHT - BOTTOM
    for count in range(1, 42):
        x = LEFT + count * step
        low, high = known[count] * scale, every[count] * scale
        bar = f'<rect x="{x:.1f}" width="{step - 3:.1f}" '
        if low:
            out.append(
                f'{bar}y="{base - low:.1f}" height="{low:.1f}" '
                f'fill="{AMBER}"/>'
            )
        if high > low:
            gap = 2 if low else 0
            out.append(
                f'{bar}y="{base - high:.1f}" '
                f'height="{max(high - low - gap, 0.5):.1f}" fill="{RIM}"/>'
            )
        if count % 5 == 0:
            out.append(
                text(x + step / 2 - 1.5, base + 20, str(count),
                     text_anchor="middle")
            )  # fmt: skip
    out += [
        text(LEFT, 26, "Meanings", fill=TEXT, font_weight="600"),
        f'<rect x="{LEFT + 110}" y="15" width="13" height="13" '
        f'fill="{AMBER}"/>',
        text(LEFT + 130, 26, "with a Nulsa root"),
        f'<rect x="{LEFT + 280}" y="15" width="13" height="13" '
        f'fill="{RIM}"/>',
        text(LEFT + 300, 26, "without"),
        text(WIDTH - RIGHT, HEIGHT - 10,
             "Languages, out of 41, that have a single unbuilt word for it",
             text_anchor="end"),
        "</svg>",
    ]  # fmt: skip

    return "\n".join(out) + "\n"


def sayable() -> dict[str, list[frozenset[str]]]:
    """The roots that each understood translation needs, by sentence."""
    found = results()
    needs = {}
    for writer in WRITERS:
        for number, row in translations(writer).items():
            if number[0] != "c" and found[writer, number] in RANK[:2]:
                needs.setdefault(number, []).append(
                    frozenset(parts(row["nulsa"]))
                )

    return needs


def curve(order: list[str], needs: dict) -> list[int]:
    """How many sentences can be said after each new root."""
    known, counts = set(), []
    for bones in order:
        known.add(bones)
        counts.append(
            sum(any(n <= known for n in ways) for ways in needs.values())
        )

    return counts


def quickest(needs: dict, every: list[str]) -> list[str]:
    """Take next the roots that finish a sentence for the fewest new words."""
    order: list[str] = []
    left = dict(needs)
    while left:
        known = set(order)
        costs = Counter()
        for ways in left.values():
            for missing in {way - known for way in ways}:
                costs[missing] += 1
        best = min(
            costs,
            key=lambda m: (len(m) / costs[m], len(m), sorted(m)),
        )
        order += sorted(best)
        known |= best
        left = {
            k: ways
            for k, ways in left.items()
            if not any(way <= known for way in ways)
        }

    return order + [bones for bones in every if bones not in order]


def teaching(needs: dict) -> list[str]:
    """Everyday sentences first, then the rest, then by evidence."""
    ranked = [skeleton(r["root"]) for r in table(HERE / "ranking.tsv")]
    daily = {n: ways for n, ways in needs.items() if n[0] == "e"}
    used = {bones for ways in daily.values() for way in ways for bones in way}
    first = [bones for bones in quickest(daily, ranked) if bones in used]
    later = quickest(needs, ranked)

    return first + [bones for bones in later if bones not in first]


def orders(needs: dict) -> dict[str, list[str]]:
    ranked = [skeleton(r["root"]) for r in table(HERE / "ranking.tsv")]
    # Without the roots that came after the test.
    lexicon = [
        bones
        for r in table(LEXICON / "roots.tsv")
        if (bones := skeleton(r["root"])) in ranked
    ]

    return {
        "quickest": teaching(needs),
        "evidence": ranked,
        "lexicon": lexicon,
    }


def growth(needs: dict) -> str:
    total = EVERYDAY
    daily = {n: ways for n, ways in needs.items() if n[0] == "e"}
    found = orders(needs)
    lines = {name: curve(order, daily) for name, order in found.items()}
    shuffled = []
    for seed in range(200):
        order = list(found["lexicon"])
        random.Random(seed).shuffle(order)
        shuffled.append(curve(order, daily))
    lines["random"] = [
        statistics.median(c[n] for c in shuffled) for n in range(len(order))
    ]
    wide = (WIDTH - LEFT - RIGHT) / 230
    tall = (HEIGHT - TOP - BOTTOM) / 100
    out = frame("Everyday sentences you can say as you learn more roots")
    out += [grid(n * tall, f"{n}%") for n in (0, 25, 50, 75, 100)]
    base = HEIGHT - BOTTOM
    shown = {
        "quickest": (AMBER, "our teaching order"),
        "evidence": (SEA, "strongest evidence first"),
        "random": (RIM, "any order"),
    }
    for name, (colour, _) in shown.items():
        points = " ".join(
            f"{LEFT + n * wide:.1f},{base - 100 * c / total * tall:.1f}"
            for n, c in enumerate([0, *lines[name]])
        )
        out.append(
            f'<polyline points="{points}" fill="none" stroke="{colour}" '
            'stroke-width="2" stroke-linejoin="round"/>'
        )
    out += [
        text(LEFT + n * wide, base + 20, str(n), text_anchor="middle")
        for n in (0, 50, 100, 150, 200, 230)
    ]
    out.append(text(LEFT, 26, "Sentences", fill=TEXT, font_weight="600"))
    x = LEFT + 110
    for colour, label in shown.values():
        out.append(
            f'<line x1="{x}" x2="{x + 22}" y1="21" y2="21" '
            f'stroke="{colour}" stroke-width="3"/>' + text(x + 30, 26, label)
        )
        x += 60 + 7.6 * len(label)
    out += [
        text(WIDTH - RIGHT, HEIGHT - 10, "Roots you know", text_anchor="end"),
        "</svg>",
    ]
    for name, line in lines.items():
        marks = {n: round(100 * line[n - 1] / total) for n in (50, 100, 150)}
        print(name, marks, "all:", round(100 * line[-1] / total))
    names = {
        skeleton(r["root"]): r["root"] for r in table(LEXICON / "roots.tsv")
    }
    order = [names[bones] for bones in found["quickest"]]
    # No sentence in the test could use a newer root, but each was added
    # because everyday speech needs it. So they follow the everyday ones.
    used = {bones for ways in daily.values() for way in ways for bones in way}
    everyday = sum(bones in used for bones in found["quickest"])
    order[everyday:everyday] = [r for r in names.values() if r not in order]
    (LEXICON / "learning-order.txt").write_text("\n".join(order) + "\n")
    counts = lines["quickest"]
    print("everyday:", {n: f"{counts[n - 1]} of 182" for n in (25, 50, 100)})
    print("first 50:", " ".join(order[:50]))

    return "\n".join(out) + "\n"


if __name__ == "__main__":
    (ASSETS / "plain-words.svg").write_text(languages())
    (ASSETS / "learning-curve.svg").write_text(growth(sayable()))
