"""Would more roots help? What a bigger vocabulary buys, and what it costs.

It counts how many of WOLD's meanings a language gives a plain word, how much
shorter our translations would be if their compounds were roots, and how many
roots sound alike.
"""

from collections import Counter
from pathlib import Path
from statistics import mean

from completeness import WRITERS, table, translations
from root_worth import HERE, LANGUAGES, LEXICON

from conlang.vocabulary import AVOID, distance
from conlang.words import MEDIALS, ONSETS, VOWELS, read, skeleton

FRESH = Path(__file__).parent / "completeness"
STEPS = (9, 66, 100, 200, 478)


def outside() -> None:
    rows = [r for r in table(HERE / "outside.tsv") if r["plain"]]
    plain = sum(int(r["plain"]) for r in rows)
    said = sum(int(r["said"]) for r in rows)
    print(
        f"{len(rows)} meanings. On average a language has a word for "
        f"{said / LANGUAGES:.0f} and a plain word for {plain / LANGUAGES:.0f}"
    )


def texts() -> list[str]:
    """Every everyday and structure translation, by both writers."""
    found = [
        row["nulsa"]
        for writer in WRITERS
        for number, row in translations(writer).items()
        if number[0] != "c"
    ]
    for writer in WRITERS:
        found += [r["nulsa"] for r in table(FRESH / f"fresh-{writer}.tsv")]

    return [text for text in found if text]


def length() -> None:
    """Syllables saved if the most costly compounds became roots."""
    built, total, words, given = Counter(), 0, 0, texts()
    for text in given:
        for word in read(text):
            total += sum(letter in VOWELS for letter in word.text.lower())
            words += word.kind == "word"
            if word.kind == "word" and len(word.roots) > 1:
                # The joins matter, but not the respects or the ending.
                *links, last = [skeleton(r) + r[-1] for r in word.roots]
                built[(*links, last[:-1])] += 1
    print(
        f"{len(given)} translations, {total} syllables. {built.total()} of "
        f"{words} content words are built, {len(built)} different ones"
    )
    for size in (2, 3):
        saved = sorted(
            ((2 * len(k) - size) * n for k, n in built.items()), reverse=True
        )
        shares = (f"{n}: {sum(saved[:n]) / total:.1%}" for n in STEPS)
        print(f"saved by new roots of {size} syllables:", ", ".join(shares))


def crowding() -> None:
    """Sound-alikes: one slot differs, and only within p t k, l r and so on."""
    bones = [skeleton(r["root"]) for r in table(LEXICON / "roots.tsv")]
    used = [tuple(b.split("-")) for b in bones]
    shapes = [(a, b) for a in ONSETS for b in MEDIALS if (a, b) not in AVOID]
    # The nine freest shapes, as a guess at where the next roots would go.
    free = sorted(
        (s for s in shapes if s not in used),
        key=lambda s: sum(distance(s, b) == 0.5 for b in used),
    )
    for label, group in (
        ("now", used),
        ("nine more", used + free[:9]),
        ("every shape used", shapes),
    ):
        near = mean(sum(distance(a, b) == 0.5 for b in group) for a in group)
        print(f"{label}: {len(group)} roots, {near:.1f} sound-alikes each")


if __name__ == "__main__":
    outside()
    length()
    crowding()
