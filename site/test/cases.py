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
TURNS = (
    "ar al parne il karyo nara; ar xe karyo nara; as ol karyo; ar ak ol karyo;"
    "ar ha; ar ak ha; ar karyo; ar al parne; ar il karyo ox parne; ar wi rafe;"
    "ar al kani ux we il karyo ox kani nara; ar al rati ux; os xo; ak or laro;"
    "ar al parne ha; ar ak wi rafe ha; ar rati ux; or en mafa; as ye karyo;"
    "ar al kani ux al rati ux; ar ak uk ha; ak ar ha; as xi ux; as lalo;"
    "ar parne karyo laro nara; ir we ak ol laro parta"
).split(";")


def verdict(text: str) -> dict:
    try:
        trees = parses(text)
    except ValueError:
        return {"text": text, "error": True}
    (tree,) = trees if len(trees) == 1 else [("text", [])]

    return {
        "text": text,
        "parses": len(trees),
        "short": sum(name == "short" for name, _ in tree[1]),
        "problems": problems(tree),
    }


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
        speaker, rng = Speaker(seed), random.Random(seed)
        words, reply = speaker.sentence(), speaker.reply()
        texts += [" ".join(words), " ".join(damaged(words, rng))]
        texts.append(f"{' '.join(words)}. {' '.join(reply)}. or karyo.")
        texts.append(". ".join(rng.choices(TURNS, k=rng.randint(2, 6))))
    texts.append(". ".join(examples()[:4]))
    json.dump([verdict(t) for t in texts], sys.stdout)


if __name__ == "__main__":
    main()
