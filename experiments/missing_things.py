"""Which words for things does Nulsa miss most often?

Usage: missing_things.py ENG_TSV [NUMBER]

ENG_TSV is the export of English sentences from downloads.tatoeba.org (id,
language, text). It counts how many sentences hold each word that the
translator's word list lacks. A noun is a word that somebody put "a", "the"
or an owner before, often enough, so read the list before you use it.
"""

import re
import sys
from collections import Counter
from itertools import pairwise
from pathlib import Path

LEXICON = Path(__file__).parent.parent / "lexicon"
BEFORE = set(
    "a an the my your his her our their this that these those some".split()
)
WORD = re.compile(r"[a-z]+")
SAME = {
    "telephone": "phone", "bike": "bicycle", "kitten": "cat",
    "puppy": "dog", "mice": "mouse", "wolves": "wolf",
}  # fmt: skip
KNOWN = "dog cat animal tree plant oak pine wine salt".split()


def known() -> set[str]:
    rows = (LEXICON / "english.tsv").read_text().splitlines()[1:]
    found = set()
    for row in rows:
        english, _, _, _, more, *_ = [*row.split("\t"), "", "", "", ""]
        found |= {*english.split(), *more.split()}

    return found


def single(word: str, seen: Counter[str]) -> str:
    """Drop a plural ending when the shorter word is there too."""
    ends = (("ies", "y"), ("s", ""), ("es", ""))
    for end, new in ends:
        short = word.removesuffix(end) + new
        if word.endswith(end) and len(short) > 2 and seen[short] > 9:
            return SAME.get(short, short)

    return SAME.get(word, word)


def main(path: Path, number: int) -> None:
    with path.open() as file:
        texts = [line.split("\t", 2)[2].lower() for line in file]
    seen = Counter(word for text in texts for word in WORD.findall(text))
    fold = {word: single(word, seen) for word in seen}
    # "A dog sees two dogs" is one sentence with a dog in it.
    uses, marked = Counter(), Counter()
    for text in texts:
        found = WORD.findall(text)
        uses.update({fold[word] for word in found})
        marked.update(
            {
                fold[word]
                for before, word in pairwise(found)
                if before in BEFORE
            }
        )
    ours = known()
    print(f"{len(texts)} sentences")
    print("for comparison:", {word: uses[word] for word in KNOWN})
    missing = [
        (count, word)
        for word, count in uses.most_common()
        if word not in ours and marked[word] > count / 4
    ]
    for count, word in missing[:number]:
        print(f"{word}\t{count}")


if __name__ == "__main__":
    main(Path(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 100)
