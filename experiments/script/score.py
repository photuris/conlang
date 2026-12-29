"""Score the reading test: words right, and letters right by edit distance."""

import json
import re
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path

HERE = Path(__file__).parent


def distance(one: str, other: str) -> int:
    row = list(range(len(other) + 1))
    for i, a in enumerate(one, 1):
        last, row[0] = row[0], i
        for j, b in enumerate(other, 1):
            last, row[j] = (
                row[j],
                min(row[j] + 1, row[j - 1] + 1, last + (a != b)),
            )

    return row[-1]


def score(folder: Path) -> None:
    key = json.loads((folder / "key.json").read_text())
    slips: Counter[str] = Counter()
    for file in sorted(folder.glob("read-*.txt")):
        page, answers = "", {}
        for line in file.read_text().splitlines():
            if line.strip() in key:
                page = line.strip()
            elif found := re.match(r"(\d): (.+)", line):
                answers[page, int(found[1])] = found[2].split()
        for page, rows in key.items():
            right = total = wrong = 0
            for i, row in enumerate(rows, 1):
                given = answers.get((page, i), [])
                given += [""] * (len(row) - len(given))
                for want, got in zip(row, given, strict=False):
                    right += want == got
                    total += len(want)
                    wrong += min(distance(want, got), len(want))
                    for tag, a, b, c, d in SequenceMatcher(
                        None, want, got
                    ).get_opcodes():
                        if tag != "equal":
                            slips[f"{want[a:b]}>{got[c:d]}"] += 1
            words = sum(map(len, rows))
            print(
                f"{file.stem[5:]:10} {page:11} words {right}/{words}  "
                f"letters {1 - wrong / total:.0%}"
            )
    print(
        f"{folder.name} slips:",
        *(f"{k} ({n})" for k, n in slips.most_common(20)),
    )


if __name__ == "__main__":
    for folder in sorted(HERE.glob("round-*")):
        score(folder)
