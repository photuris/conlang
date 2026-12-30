"""Draw the test sentences.

Usage: completeness_sample.py TATOEBA_DIR STRUCTURE_HTML OUT_DIR
       completeness_sample.py TATOEBA_DIR fresh

The second form draws 100 more everyday sentences that the first did not use.

TATOEBA_DIR holds eng.tsv (id, language, text) and linkcounts.tsv (id, number
of translations), both made from the exports at downloads.tatoeba.org.
STRUCTURE_HTML is the mirror of the 218 syntax test cases at
cofl.github.io/conlang/resources/mirror/conlang-syntax-test-cases.html.
"""

import csv
import html
import random
import re
import sys
from pathlib import Path

SEED = 20261229
LINKS = 60
HERE = Path(__file__).parent / "completeness"
STRATA = ((1, 2, 40), (3, 4, 70), (5, 99, 72))
FRESH_SEED = 20261230
FRESH = ((1, 2, 22), (3, 4, 38), (5, 99, 40))
RUDE = re.compile(r"fuck|shit|bitch|ass\b|damn|sex", re.IGNORECASE)
SAME = {
    "i": "P", "you": "P", "he": "P", "she": "P", "we": "P", "they": "P",
    "it": "P", "me": "P", "him": "P", "her": "P", "us": "P", "them": "P",
    "my": "PS", "your": "PS", "his": "PS", "our": "PS", "their": "PS",
    "am": "be", "is": "be", "are": "be", "was": "be", "were": "be",
}  # fmt: skip
SHORT = (
    ("n't", " not"), ("'re", " are"), ("'m", " am"), ("'ll", " will"),
    ("'ve", " have"), ("what's", "what is"), ("it's", "it is"),
    ("that's", "that is"), ("let's", "let us"),
)  # fmt: skip


def words(text: str) -> list[str]:
    return re.findall(r"[\w'\u2019]+", text)


def shape(text: str) -> str:
    """The sentence without the differences between near-duplicates."""
    plain = text.lower().replace("\u2019", "'")
    for short, long in SHORT:
        plain = plain.replace(short, long)

    return " ".join(SAME.get(w, w) for w in words(plain))


def popular(folder: Path) -> tuple[dict[str, str], list[str]]:
    """Every English sentence, and the popular ones without duplicates."""
    text = {}
    with (folder / "eng.tsv").open() as lines:
        for line in lines:
            number, _, sentence = line.rstrip("\n").split("\t", 2)
            text[number] = sentence
    counts = (
        line.split("\t")
        for line in (folder / "linkcounts.tsv").read_text().splitlines()
    )
    pool = sorted(
        ((int(n), i) for i, n in counts if int(n) >= LINKS and i in text),
        key=lambda row: (-row[0], int(row[1])),
    )
    kept = {}
    for _, number in pool:
        if not RUDE.search(text[number]):
            kept.setdefault(shape(text[number]), number)
    print(f"{len(pool)} popular sentences, {len(kept)} after duplicates")

    return text, list(kept.values())


def draw(
    text: dict[str, str],
    pool: list[str],
    strata: tuple[tuple[int, int, int], ...],
    seed: int,
) -> list[str]:
    chosen = []
    for low, high, size in strata:
        group = [i for i in pool if low <= len(words(text[i])) <= high]
        chosen += random.Random(seed).sample(group, size)

    return chosen


def everyday(folder: Path) -> list[tuple[str, str, str]]:
    text, pool = popular(folder)
    chosen = draw(text, pool, STRATA, SEED)

    return [(f"e{n:03}", i, text[i]) for n, i in enumerate(chosen, 1)]


def write(path: Path, rows: list[tuple[str, str, str]]) -> None:
    with path.open("w", newline="") as file:
        out = csv.writer(file, delimiter="\t", lineterminator="\n")
        out.writerow(["id", "tatoeba", "english"])
        out.writerows(rows)


def fresh(folder: Path) -> None:
    text, pool = popular(folder)
    used = {i for _, i, _ in everyday(folder)}
    chosen = draw(text, [i for i in pool if i not in used], FRESH, FRESH_SEED)
    write(
        HERE / "fresh.tsv",
        [(f"f{n:03}", i, text[i]) for n, i in enumerate(chosen, 1)],
    )


def structure(page: Path) -> list[tuple[str, str]]:
    plain = html.unescape(re.sub(r"<[^>]+>", "", page.read_text()))
    lines = [line.strip() for line in plain.splitlines() if line.strip()]
    first = lines.index("Without further ado, the list:") + 1

    return [(f"s{n:03}", line) for n, line in enumerate(lines[first:], 1)]


def main() -> None:
    if sys.argv[2:] == ["fresh"]:
        fresh(Path(sys.argv[1]))
        return
    tatoeba, page, out = map(Path, sys.argv[1:])
    daily = everyday(tatoeba)
    write(HERE / "everyday.tsv", daily)
    cases = structure(page)
    contrast = [
        tuple(line.split("\t"))
        for line in (HERE / "contrast.tsv").read_text().splitlines()[1:]
    ]
    whole = [*cases, *((i, text) for i, _, text in daily), *contrast]
    print(f"{len(cases)} structure, {len(daily)} everyday, {len(contrast)}")
    random.Random(SEED).shuffle(whole)
    for part in range(4):
        lines = [f"{i}\t{text}" for i, text in whole[part::4]]
        (out / f"part-{part + 1}.tsv").write_text(
            "id\tenglish\n" + "\n".join(lines) + "\n"
        )


if __name__ == "__main__":
    main()
