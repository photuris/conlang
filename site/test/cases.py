"""Print sentences and what the Python checker says, as JSON."""

import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "tests"))

from speech import Speaker
from test_docs import examples

from conlang.grammar import parses, problems

SEEDS = 3000


def verdict(text: str) -> dict:
    try:
        trees = parses(text)
    except ValueError:
        return {"text": text, "error": True}
    found = problems(trees[0]) if len(trees) == 1 else []

    return {"text": text, "parses": len(trees), "problems": found}


def damaged(words: list[str], rng: random.Random) -> list[str]:
    """Drop, repeat, swap or misspell one word."""
    out, i, j = list(words), *rng.choices(range(len(words)), k=2)
    match rng.randrange(4):
        case 0:
            del out[i]
        case 1:
            out.insert(i, out[j])
        case 2:
            out[i], out[j] = out[j], out[i]
        case 3:
            out[i] = out[i][:-1] + rng.choice("aeiourk")

    return out


def main() -> None:
    texts = examples()
    for seed in range(SEEDS):
        words = Speaker(seed).sentence()
        rng = random.Random(seed)
        texts += [" ".join(words), " ".join(damaged(words, rng))]
    texts.append(". ".join(examples()[:4]))
    json.dump([verdict(t) for t in texts], sys.stdout)


if __name__ == "__main__":
    main()
