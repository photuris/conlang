"""Which vowels each stress rule makes you hear, over the documented examples.

Usage: PYTHONPATH=tests uv run python experiments/stress.py
"""

from collections import Counter

from test_docs import examples

from conlang.speak import stresses
from conlang.words import read


def main() -> None:
    sentences = {tuple(read(s)) for s in examples()}
    print(f"{len(sentences)} sentences, names and pronouns left out")
    for sung in (False, True):
        heard = Counter(
            word.text[stressed]
            for words in sentences
            for word, stressed in zip(
                words, stresses(words, sung=sung), strict=True
            )
            if word.kind == "word" and stressed is not None
        )
        shares = ", ".join(
            f"{v} {heard[v] / heard.total():.0%}" for v in "aeiou"
        )
        print(f"{'second to last' if sung else 'last'}: {shares}")


if __name__ == "__main__":
    main()
