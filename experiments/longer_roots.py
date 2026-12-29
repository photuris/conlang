"""Would roots with a third slot, such as saralta, still split one way?

An exact search, not a sample. It walks two readings of the same letters side
by side and looks for a point where both are complete and they have differed.
Names are left out, because they need a pause anyway.
"""

from collections import defaultdict

from conlang.words import (
    CODAS,
    MEDIALS,
    ONSETS,
    PRONOUNS,
    SEAM,
    VOWELS,
)

type Moves = dict[str, dict[str, set[str]]]


def moves(third: list[str]) -> Moves:
    """The letters that lead from one place in a word to the next."""
    found: Moves = defaultdict(lambda: defaultdict(set))

    def spell(start: str, slots: list, end: str) -> None:
        here = start
        for i, slot in enumerate(slots, 1):
            there = end if i == len(slots) else f"{start}{len(slots)}{end}{i}"
            for text in slot:
                first, last = text[0], text[-1]
                if len(text) == 1:
                    found[here][first].add(there)
                else:
                    found[here][first].add(f"{here}{first}{there}")
                    found[f"{here}{first}{there}"][last].add(there)
            here = there

    spell("word", [PRONOUNS, VOWELS], "small")
    spell("word", [VOWELS, CODAS], "small")
    for start in ("word", "seam"):
        root = [ONSETS, VOWELS, MEDIALS, VOWELS]
        spell(start, root, "root")
        if third:
            spell(start, [*root, third, VOWELS], "root")
    found["root"][SEAM].add("seam")

    return found


def two_readings(third: list[str]) -> str | None:
    """The shortest string that divides into words in two ways, if any."""
    table = moves(third)
    ends = ("small", "root")

    def after(place: str, letter: str) -> set[tuple[str, bool]]:
        found = {(p, False) for p in table[place][letter]}
        if place in ends:
            found |= {(p, True) for p in table["word"][letter]}

        return found

    letters = sorted({*ONSETS, *PRONOUNS, *VOWELS, *CODAS})
    seen = {("word", "word", False): ""}
    queue = list(seen)
    for state in queue:
        one, two, differ = state
        if differ and one in ends and two in ends:
            return seen[state]
        for letter in letters:
            for a, cut_a in after(one, letter):
                for b, cut_b in after(two, letter):
                    new = (a, b, differ or a != b or cut_a != cut_b)
                    if new not in seen:
                        seen[new] = seen[state] + letter
                        queue.append(new)

    return None


if __name__ == "__main__":
    print("roots as they are:", two_readings([]))
    failing = {m: two_readings([m]) for m in MEDIALS}
    safe = [m for m in MEDIALS if not failing[m]]
    print("safe third slots:", *safe)
    print("all of those at once:", two_readings(safe))
    print("shapes they add:", len(ONSETS) * len(MEDIALS) * len(safe))
    print("unsafe:", {m: text for m, text in failing.items() if text})
