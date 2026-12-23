"""Can a newcomer guess each cell from the vowel senses alone?

Wave 1 tests the designers' table. Wave 2 tests the table that wave 1's
respondents preferred, on models that did not take part in wave 1.

Usage: python experiments/guess_table.py prompts|score 1|2
"""

import json
import random
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).parent / "guess-table"
VOWELS = "aeiou"
WAVE_1 = {
    "R. Opens a claim and says how the speaker knows": [
        "not saying how I know",
        "someone told me",
        "I perceived it",
        "I feel it or remember it",
        "I worked it out by reasoning",
    ],
    "S. Opens a question and says what kind of answer is wanted": [
        "an answer on any basis",
        "what you have heard from others",
        "what you can see or hear",
        "what it is like for you",
        "what you reckon",
    ],
    "M. Opens a sentence that is not a claim": [
        "I hereby declare it so",
        "a rule or duty requires it",
        "imagine it, suppose it",
        "I wish it were so",
        "please do it, let's do it",
    ],
    "L. Stands before a noun and says which one": [
        "every one",
        "a certain one, already settled",
        "this one, that one",
        "some amount",
        "one, which may differ from case to case",
    ],
    "N. Opens a clause inside a sentence": [
        "if, given that",
        "because",
        "which (describes the noun before it)",
        "that (the content of knowing or saying)",
        "so that",
    ],
    "X. Links or closes": [
        "and",
        "or",
        "namely",
        "end of the clause",
        "per, depending on",
    ],
    "K. Ways of being false": [
        "plain not",
        "no longer",
        "only seemingly: looks true but is not",
        "not in the least",
        "not yet",
    ],
}
WAVE_2 = {
    "R. Opens a claim and says how the speaker knows": [
        "not saying how I know",
        "someone told me",
        "I feel it or remember it",
        "I perceived the thing itself",
        "I worked it out by reasoning",
    ],
    "S. Opens a question and says what kind of answer is wanted": [
        "an answer on any basis",
        "what you have heard from others",
        "what you feel or remember",
        "what you have seen of the thing itself",
        "what you reckon",
    ],
    "M. Opens a sentence that is not a claim": [
        "I hereby declare it so",
        "I wish it were so",
        "imagine it, suppose it",
        "a rule or duty requires it",
        "please do it, let's do it",
    ],
    "L. Stands before a noun and says which one": [
        "every one",
        "some amount",
        "one, which may differ from case to case",
        "a certain one, already settled",
        "this one, that one",
    ],
    "N. Opens a clause inside a sentence": [
        "that (the content of knowing or saying)",
        "because",
        "if, given that",
        "which (describes the noun before it)",
        "so that",
    ],
    "X. Links or closes": [
        "and",
        "or",
        "namely",
        "per, depending on",
        "end of the clause",
    ],
    "K. Ways of being false (o is unused: write 0 for it)": [
        "plain not",
        "no longer",
        "only seemingly: looks true but is not",
        None,
        "not yet",
    ],
    "T. The last vowel of a word: its part in the sentence": [
        "the thing being said: the predicate",
        "the doer or the cause",
        "a quality or manner",
        "the one affected or described",
        "the recipient or the goal",
    ],
    "V. The first vowel of a noun: in what respect it counts as one": [
        "all round, everything taken together",
        "by origin: birth, making or official act",
        "by form: how it looks or behaves",
        "by substance: what it is made of",
        "by function: the job it does",
    ],
    "C. The vowel joining two nouns, K and Y": [
        "a Y that is also a K",
        "a Y from K",
        "a Y that resembles K",
        "a Y made of K",
        "a Y for K",
    ],
}
WAVES = {
    "1": (
        WAVE_1,
        "haiku sonnet fable luna sol hydrogen argon kimi glm".split(),
    ),
    "2": (
        WAVE_2,
        "opus55 sonnet55 sol62 terra flash38 dsv4 dsflash glmflash".split(),
    ),
}
INTRO = """\
This is a guessing game about an invented language. Use no tools and read no
files. Work only from what is written here.

The language has five vowels, and each has one core sense:

a = the whole
e = out of
i = like
o = of
u = toward

Small words are a vowel plus a consonant. The consonant gives the family. The
vowel picks one of five meanings in that family. Below, each family's five
meanings are listed in random order. For each family, match each vowel to one
meaning, using every meaning once.

Reply with exactly {count} lines and nothing else. Each line is the family
letter followed by the numbers of the meanings for a, e, i, o, u in that order.
Example of the format: R 3 1 5 2 4
"""


def shuffled(who: str, columns: dict) -> dict[str, list[int]]:
    rng = random.Random(f"guess-{who}")
    orders = {}
    for name, meanings in columns.items():
        used = [i for i in range(5) if meanings[i]]
        orders[name] = rng.sample(used, len(used))

    return orders


def prompts(wave: str) -> None:
    columns, respondents = WAVES[wave]
    count = {7: "seven", 10: "ten"}[len(columns)]
    for who in respondents:
        lines = [INTRO.format(count=count)]
        for name, order in shuffled(who, columns).items():
            lines.append(f"\n{name}")
            lines += [
                f"  {n}. {columns[name][i]}"
                for n, i in enumerate(order, start=1)
            ]
        text = "\n".join(lines) + "\n"
        (HERE / f"prompt-{who}.txt").write_text(text)


def score(wave: str) -> None:
    columns, _ = WAVES[wave]
    answers = json.loads((HERE / f"answers-{wave}.json").read_text())
    hits: dict[str, int] = defaultdict(int)
    per_model = {}
    for who, reply in answers.items():
        rows = {line[0]: line.split()[1:] for line in reply}
        total = 0
        for name, order in shuffled(who, columns).items():
            for v, number in enumerate(rows[name[0]]):
                if number == "0":
                    continue
                hit = order[int(number) - 1] == v
                hits[VOWELS[v] + name[0].lower()] += hit
                total += hit
        per_model[who] = total
    n = len(answers)
    print("| | " + " | ".join(c[0] for c in columns) + " |")
    print("| --- " * (len(columns) + 1) + "|")
    for i, v in enumerate(VOWELS):
        row = [
            f"{hits[v + c[0].lower()]}/{n}" if columns[c][i] else "empty"
            for c in columns
        ]
        print(f"| **{v}** | " + " | ".join(row) + " |")
    cells = sum(m is not None for ms in columns.values() for m in ms)
    chance = len(columns)
    print(f"\nright out of {cells} (chance is {chance}):", per_model)


if __name__ == "__main__":
    {"prompts": prompts, "score": score}[sys.argv[1]](sys.argv[2])
