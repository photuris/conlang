"""Do independent models agree on the respect in which a word is judged?

Usage: python experiments/home_lens.py prompt|score
"""

import itertools
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).parent.parent
HERE = ROOT / "experiments" / "home-lens"
INTRO = """\
Use no tools beyond reading this file, and work only from what is written here.

For each concept below, decide which ONE respect people mainly rely on when
they judge whether something really is that kind of thing.

a = all round: everything taken together, no single respect stands out
e = by origin: where it came from, birth, making, or an official act
i = by form: how it looks, sounds, feels or behaves
o = by substance: what it is made of, its inner stuff
u = by function: the job it does, what it is for

Reply with one line per concept: its number, a space and one letter. No other
text. Give every number from 1 to {n}.
"""


def meanings() -> list[tuple[str, str]]:
    found = []
    for line in (ROOT / "lexicon/meanings.txt").read_text().splitlines():
        field, rest = line.split(": ", 1)
        found += [(field, m) for m in rest.split("; ")]

    return found


def prompt() -> None:
    words = meanings()
    lines = [INTRO.format(n=len(words))]
    lines += [f"{i}. {m}" for i, (_, m) in enumerate(words, start=1)]
    (HERE / "prompt.txt").write_text("\n".join(lines) + "\n")


def votes() -> dict[str, str]:
    """One string of letters per model, in the order of the list."""
    return json.loads((HERE / "votes.json").read_text())


def score() -> None:
    ballots = votes()
    words = meanings()[: len(next(iter(ballots.values())))]
    pairs = list(itertools.combinations(ballots.values(), 2))
    same = sum(x == y for a, b in pairs for x, y in zip(a, b, strict=True)) / (
        len(pairs) * len(words)
    )
    share = Counter("".join(ballots.values()))
    total = sum(share.values())
    chance = sum((n / total) ** 2 for n in share.values())
    print(f"pairwise agreement {same:.0%}, chance {chance:.0%}")
    print(f"kappa {(same - chance) / (1 - chance):.2f}")
    print({v: f"{share[v] / total:.0%}" for v in "aeiou"})
    for size in range(len(ballots), 1, -1):
        found = [
            m
            for i, (_, m) in enumerate(words)
            if Counter(b[i] for b in ballots.values()).most_common(1)[0][1]
            == size
        ]
        print(f"{size}/{len(ballots)} agree: {len(found)} words")


if __name__ == "__main__":
    {"prompt": prompt, "score": score}[sys.argv[1]]()
