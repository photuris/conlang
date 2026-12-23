"""Do models agree more when they answer by respect than with one yes or no?"""

import itertools
import re
from pathlib import Path

HERE = Path(__file__).parent / "lens"
RESPECTS = ("origin", "form", "substance", "function")


def answers(name: str) -> list[str]:
    lines = (HERE / name).read_text().split("\n")

    return [
        re.sub(r"[^yn]", "", x.split(None, 1)[1].lower())
        for x in lines
        if x.strip()
    ]


def kappa(ballots: list[str]) -> tuple[float, float]:
    """Raw pairwise agreement, and agreement above chance."""
    pairs = list(itertools.combinations(ballots, 2))
    same = sum(x == y for a, b in pairs for x, y in zip(a, b, strict=True)) / (
        len(pairs) * len(ballots[0])
    )
    yes = "".join(ballots).count("y") / (len(ballots) * len(ballots[0]))
    chance = yes**2 + (1 - yes) ** 2

    return same, (same - chance) / (1 - chance)


def main() -> None:
    names = sorted(
        p.stem.removeprefix("two-")
        for p in HERE.glob("two-*.txt")
        if (HERE / f"one-{p.stem.removeprefix('two-')}.txt").exists()
    )
    plain = ["".join(answers(f"one-{n}.txt")) for n in names]
    split = [answers(f"two-{n}.txt") for n in names]
    if {len(p) for p in plain} != {24} or {
        len(x) for s in split for x in s
    } != {4}:
        raise ValueError("malformed reply")
    print(len(names), "models:", ", ".join(names))
    print("| Question | Raw agreement | Above chance (kappa) |")
    print("| --- | --- | --- |")
    print("| plain yes or no | {:.0%} | {:.2f} |".format(*kappa(plain)))
    every = ["".join(s) for s in split]
    print("| all four respects | {:.0%} | {:.2f} |".format(*kappa(every)))
    for i, respect in enumerate(RESPECTS):
        one = ["".join(x[i] for x in s) for s in split]
        print("| by {} | {:.0%} | {:.2f} |".format(respect, *kappa(one)))
    items = [
        x.split(". ", 1)[1]
        for x in (HERE / "part1.md").read_text().splitlines()
        if re.match(r"\d+\. ", x)
    ]
    print("\nitem: plain yes votes; yes votes by respect")
    for i, item in enumerate(items):
        votes = [sum(s[i][r] == "y" for s in split) for r in range(4)]
        print(f"{item}: {sum(p[i] == 'y' for p in plain)}; {votes}")


if __name__ == "__main__":
    main()
