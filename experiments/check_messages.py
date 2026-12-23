"""How many of the newcomers' sentences are correct?"""

import re
from pathlib import Path

from conlang.gloss import gloss
from conlang.grammar import parses, problems

HERE = Path(__file__).parent / "relay"


def fault(text: str) -> str | None:
    try:
        trees = parses(text)
        gloss(text)
    except ValueError as error:
        return str(error)
    if len(trees) != 1:
        return f"{len(trees)} parses"

    return "; ".join(problems(trees[0])) or None


def main() -> None:
    for path in sorted(HERE.glob("*/msg-*.txt")):
        lines = [x for x in path.read_text().splitlines() if x.strip()]
        texts = [re.sub(r"^\d+[.)]\s*", "", x) for x in lines]
        faults = {i: fault(t) for i, t in enumerate(texts, start=1)}
        bad = {i: f for i, f in faults.items() if f}
        name = path.stem.removeprefix("msg-")
        good = f"{len(texts) - len(bad)}/{len(texts)}"
        print(f"{path.parent.name} {name}: {good} correct")
        for i, reason in bad.items():
            print(f"   {i}. {texts[i - 1]}\n      {reason}")


if __name__ == "__main__":
    main()
