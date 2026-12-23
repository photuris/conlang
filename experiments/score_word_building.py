"""Score the word-building quiz.

Usage: uv run python experiments/score_word_building.py
"""

import json
import re
from pathlib import Path

HERE = Path(__file__).parent / "word-building"


def main() -> None:
    key = json.loads((HERE / "key.json").read_text())
    for path in sorted(HERE.glob("reply-*.txt")):
        found = re.findall(r"^([AB])(\d+)\s+(.+)$", path.read_text(), re.M)
        reply = {(part, int(n)): text.strip(" .`") for part, n, text in found}
        if len(reply) != len(key["A"]) + len(key["B"]):
            raise ValueError(f"{path.name}: {len(reply)} answers")
        missed = [
            f"A{i} {reply['A', i]}, not {right}"
            for i, right in enumerate(key["A"], 1)
            if reply["A", i] != right
        ]
        failed = [
            f"B{i} {reply['B', i]}"
            for i, accepted in enumerate(key["B"], 1)
            if reply["B", i] not in accepted
        ]
        print(
            f"{path.stem}: understood {len(key['A']) - len(missed)}"
            f"/{len(key['A'])}, built {len(key['B']) - len(failed)}"
            f"/{len(key['B'])}. {'; '.join(missed + failed)}"
        )


if __name__ == "__main__":
    main()
