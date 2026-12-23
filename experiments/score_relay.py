"""Score readers' answers against what the English originals said."""

import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent / "relay"
QUESTIONS = [f"{n}{part}" for n in range(1, 13) for part in "ab"]
KEYS = {
    "a": dict(zip(QUESTIONS, "acbacababaabbbcceaadcbaa", strict=True)),
    "b": dict(zip(QUESTIONS, "beabbcabbbcdabeabcbadcbb", strict=True)),
}


def main() -> None:
    missed: Counter = Counter()
    for path in sorted(HERE.glob("*/ans-*.txt")):
        key = KEYS["b" if path.parent.name == "b" else "a"]
        given = dict(
            re.findall(r"^(\d+[ab])\W*([a-ez])\b", path.read_text(), re.M)
        )
        if given.keys() != key.keys():
            raise ValueError(f"{path}: expected 24 answers")
        wrong = [f"{q}:{given[q]}" for q in key if given[q] != key[q]]
        name = path.stem.removeprefix("ans-").replace("-", " ")
        print(f"{path.parent.name} {name}: {24 - len(wrong)}/24", *wrong)
        if name.startswith("nothing"):
            other = sum(given[q] == KEYS["b"][q] for q in QUESTIONS)
            print(f"   the same guesses score {other}/24 on set b")
        elif "english" not in name:
            missed.update(w.split(":")[0] for w in wrong)
    print("missed most:", missed.most_common(8))


if __name__ == "__main__":
    main()
