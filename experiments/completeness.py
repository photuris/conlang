"""Can Nulsa say it?

completeness.py check FILE    check a file of translations
completeness.py score         score the round trips
"""

import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

from conlang import grammar
from conlang.gloss import gloss

HERE = Path(__file__).parent / "completeness"
STATUS = ("full", "workaround", "cannot")
WRITERS = {"sol": "kimi", "sonnet": "hydrogen"}
JUDGES = ("glm", "deepseek")
SETS = {"e": "everyday", "s": "structure", "c": "contrast"}
RANK = ("same", "design", "less", "wrong")


def table(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as file:
        rows = csv.DictReader(file, delimiter="\t", quoting=csv.QUOTE_NONE)

        return [
            {k: (v or "").strip() for k, v in row.items() if k} for row in rows
        ]


def faults(nulsa: str) -> list[str]:
    try:
        gloss(nulsa)
        trees = grammar.parses(nulsa)
    except (ValueError, KeyError) as error:
        return [str(error)]
    if len(trees) != 1:
        return [f"{len(trees)} parses, expected 1"]
    alone = nulsa.split()[0] in ("um", "om")
    if not alone and any(name == "short" for name, _ in trees[0][1]):
        return ["no -a word, so this is a short reply to nothing"]

    return grammar.problems(trees[0])


def check(path: Path) -> bool:
    rows = table(path)
    found = []
    seen = [row["id"] for row in rows]
    found += [f"{i}: twice" for i in sorted(set(seen)) if seen.count(i) > 1]
    for row in rows:
        if row["status"] not in STATUS:
            found.append(f"{row['id']}: status '{row['status']}'")
        if row["status"] != "cannot":
            found += [
                f"{row['id']}: {fault}" for fault in faults(row["nulsa"])
            ]
    print("\n".join(found) if found else f"ok, {len(rows)} rows")

    return not found


def translations(writer: str, *, fresh: bool = False) -> dict[str, dict]:
    names = (
        [f"fresh-{writer}"]
        if fresh
        else [f"translate-{writer}-{part}" for part in range(1, 5)]
    )

    return {
        row["id"]: row for name in names for row in table(HERE / f"{name}.tsv")
    }


def listed(text: str) -> set[str]:
    return {w.strip().lower() for w in re.split("[;,]", text) if w.strip()}


Verdicts = dict[tuple[str, str], tuple[str, ...]]


def verdicts(*, fresh: bool = False) -> Verdicts:
    """What each judge said, by translator and sentence."""
    name = "fresh-key" if fresh else "judge-key"
    key = json.loads((HERE / f"{name}.json").read_text())
    files = ["fresh-judge"] if fresh else ["judge-1", "judge-2"]
    said = [
        {
            row["key"]: row["verdict"]
            for file in files
            for row in table(HERE / f"{file}-{judge}.tsv")
        }
        for judge in JUDGES
    ]

    return {
        tuple(who): tuple(judge[number] for judge in said)
        for number, who in key.items()
    }


def results(*, fresh: bool = False) -> dict[tuple[str, str], str]:
    """One result for each translation. The stricter judge decides."""
    judged = verdicts(fresh=fresh)
    found = {}
    for writer in WRITERS:
        for number, row in translations(writer, fresh=fresh).items():
            if row["status"] == "cannot":
                found[writer, number] = "cannot"
                continue
            worst = max(judged[writer, number], key=RANK.index)
            is_lucky = worst == "same" and row["status"] == "workaround"
            found[writer, number] = "lucky" if is_lucky else worst

    return found


def trust(judged: Verdicts) -> None:
    planted = [v for (who, _), v in judged.items() if who == "planted"]
    for place, judge in enumerate(JUDGES):
        missed = sum(v[place] in RANK[:2] for v in planted)
        print(f"{judge} let {missed} of {len(planted)} planted errors pass")
    real = [v for (who, _), v in judged.items() if who != "planted"]
    agree = sum(a == b for a, b in real)
    near = sum((a in RANK[:2]) == (b in RANK[:2]) for a, b in real)
    print(f"judges agree on {agree} of {len(real)}, on pass or fail {near}")


def tally(found: dict[tuple[str, str], str], sets: dict[str, str]) -> None:
    names = [*RANK, "lucky", "cannot"]
    print("\t".join(["set", "translator", *names]))
    for letter, name in sets.items():
        for writer in WRITERS:
            count = Counter(
                v
                for (who, number), v in found.items()
                if who == writer and number[0] == letter
            )
            print(name, writer, *(count[n] for n in names), sep="\t")
        ids = {n for _, n in found if n[0] == letter}
        good = sum(any(found[w, n] in RANK[:2] for w in WRITERS) for n in ids)
        print(
            f"{name}: at least one translation arrives in {good} of {len(ids)}"
        )


def gaps(*, fresh: bool = False) -> None:
    one, two = (translations(w, fresh=fresh) for w in WRITERS)
    both = Counter(
        gap
        for number in one
        for gap in listed(one[number]["missing"])
        & listed(two[number]["missing"])
    )
    print("missing in the same sentence:", dict(both.most_common()))


def score() -> None:
    trust(verdicts())
    tally(results(), SETS)
    gaps()
    if (HERE / "fresh-judge-glm.tsv").exists():
        print("\nafter the new words, 100 fresh sentences")
        trust(verdicts(fresh=True))
        tally(results(fresh=True), {"f": "fresh"})
        gaps(fresh=True)


if __name__ == "__main__":
    match sys.argv[1:]:
        case ["check", path]:
            sys.exit(not check(Path(path)))
        case ["score"]:
            score()
        case _:
            sys.exit(__doc__)
