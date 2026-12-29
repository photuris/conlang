"""Score how newcomers read short replies in full.

Usage: uv run python experiments/score_short_replies.py
"""

import re
from pathlib import Path

HERE = Path(__file__).parent / "short-replies"


def answers(path: Path) -> dict[str, str]:
    found = re.findall(r"^([12]\.\d+)\s+(.+)$", path.read_text(), re.M)

    return {number: text.strip(" .?`") for number, text in found}


def main() -> None:
    for path in sorted(HERE.glob("reply-*.txt")):
        key = answers(HERE / f"key-{path.name[len('reply-')]}.txt")
        reply = answers(path)
        if reply.keys() != key.keys():
            raise ValueError(f"{path.name}: {reply.keys() ^ key.keys()}")
        full = [n for n in key if n.startswith("1.")]
        missed = [n for n in full if reply[n] != key[n]]
        print(f"{path.stem}: {len(full) - len(missed)}/{len(full)} in full")
        for n in missed:
            print(f"  {n} {reply[n]}, not {key[n]}")
        for n in (n for n in key if n not in full):
            print(f"  {n} {reply[n]} ({key[n]})")


if __name__ == "__main__":
    main()
