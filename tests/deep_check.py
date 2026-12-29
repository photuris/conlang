"""Slow ambiguity checks, spread over half the processor cores.

Usage: python tests/deep_check.py short|merged|replies
"""

import itertools
import os
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor

from speech import Speaker

from conlang.grammar import Parser, problems
from conlang.words import classify

SYMBOLS = "il on in ax ix ox ux ak or tale talo tali tala he hi Astra".split()
MAX_WORDS = 5
SPOKEN = 3000
MAX_CONFUSABLE = 8
TWIN = dict(zip("rlmnsx", "lrnmxs", strict=True))


def parse_words(words: list[str]) -> list:
    return list(Parser([classify(w) for w in words]).text())


def short(first: str) -> Counter:
    """Count parses of every short sentence starting with this word."""
    counts: Counter = Counter()
    for size in range(MAX_WORDS):
        for rest in itertools.product(SYMBOLS, repeat=size):
            found = parse_words(["ir", first, *rest])
            if not found:
                continue
            counts["unique" if len(found) == 1 else "ambiguous"] += 1
            if len(found[0][1]) == 1 and not problems(found[0]):
                counts["one correct sentence"] += 1

    return counts


def merged(seed: int) -> Counter:
    return heard_as(Speaker(seed).sentence())


def replies(seed: int) -> Counter:
    return heard_as(Speaker(seed).reply())


def heard_as(words: list[str]) -> Counter:
    """Hear r=l, m=n, s=x and count the sentences it could have been."""
    spots = [
        i
        for i, w in enumerate(words)
        if classify(w).kind == "particle" and w[1] in TWIN
    ]
    if len(spots) > MAX_CONFUSABLE:
        return Counter(skipped_as_long=1)
    if problems(parse_words(words)[0]):
        return Counter(skipped_as_incorrect=1)
    heard: Counter = Counter()
    for flips in itertools.product((False, True), repeat=len(spots)):
        guess = list(words)
        for flip, i in zip(flips, spots, strict=True):
            if flip:
                guess[i] = guess[i][0] + TWIN[guess[i][1]]
        for tree in parse_words(guess):
            if problems(tree):
                continue
            heard["any"] += 1
            heard["one_sentence"] += len(tree[1]) == 1

    return Counter(
        checked=1,
        ambiguous_without_pause=heard["any"] > 1,
        ambiguous_with_pause=heard["one_sentence"] > 1,
    )


def main() -> None:
    seeds = range(SPOKEN)
    jobs = {
        "short": (short, SYMBOLS),
        "merged": (merged, seeds),
        "replies": (replies, seeds),
    }
    check, work = jobs[sys.argv[1]]
    chunk = 1 if check is short else 50
    workers = max(1, (os.cpu_count() or 2) // 2)
    with ProcessPoolExecutor(workers) as pool:
        total = sum(pool.map(check, work, chunksize=chunk), Counter())
    print(sys.argv[1], dict(total))
    if total["ambiguous"]:
        sys.exit("found a sentence with two parses")


if __name__ == "__main__":
    main()
