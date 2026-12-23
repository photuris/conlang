"""Choose one consonant skeleton per meaning from the council's seeds."""

import math
import random
from dataclasses import dataclass
from itertools import combinations
from pathlib import Path

from conlang.words import MEDIALS, ONSETS

LEXICON = Path(__file__).parents[2] / "lexicon"
MEMBERS = ("astra", "neon", "opus")
SOUND_ALIKE = ("ptk", "mn", "lr", "sfhx", "wy")
# Skeletons whose regular forms land on well-known insults or obscenities.
AVOID = {
    ("f", "k"), ("f", "kw"), ("f", "rt"), ("k", "nt"), ("k", "k"),
    ("k", "kw"), ("k", "l"), ("m", "rt"), ("n", "k"), ("n", "kw"),
    ("n", "s"), ("p", "k"), ("p", "p"), ("p", "s"), ("p", "t"),
    ("r", "p"), ("s", "k"), ("t", "t"),
}  # fmt: skip
# Lower is preferred. European words fit the sound system most easily, so
# without a handicap they crowd out the other two members' language areas.
SEED_COST = {"astra": 0.0, "neon": 0.0, "opus": 1.2}
COINED_COST = 2.5
UNSEEDED_COST = 5.0
STEPS = 60_000
START_HEAT = 3.0
END_HEAT = 0.02

type Skeleton = tuple[str, str]


@dataclass(frozen=True)
class Seed:
    skeleton: Skeleton
    member: str
    language: str
    source: str


def read_fields() -> dict[str, str]:
    """Meaning to field, in list order."""
    fields = {}
    for line in (LEXICON / "meanings.txt").read_text().splitlines():
        field, rest = line.split(": ", 1)
        fields |= dict.fromkeys(rest.split("; "), field)

    return fields


def read_seeds() -> dict[str, list[Seed]]:
    seeds: dict[str, list[Seed]] = {m: [] for m in read_fields()}
    for member in MEMBERS:
        path = LEXICON / f"seeds-{member}.tsv"
        for line in path.read_text().splitlines():
            meaning, first, middle, language, source = line.split("\t")
            if first not in ONSETS or middle not in MEDIALS:
                raise ValueError(f"{path.name}: illegal shape for {meaning}")
            if (first, middle) not in AVOID:
                seeds[meaning].append(
                    Seed((first, middle), member, language, source)
                )

    return seeds


def slot_distance(a: str, b: str) -> float:
    if a == b:
        return 0
    if len(a) != len(b):
        return 1
    alike = all(
        x == y or any(x in s and y in s for s in SOUND_ALIKE)
        for x, y in zip(a, b, strict=True)
    )

    return 0.5 if alike else 1


def distance(a: Skeleton, b: Skeleton) -> float:
    """0 is identical, 2 is different in both consonant slots."""
    return slot_distance(a[0], b[0]) + slot_distance(a[1], b[1])


def clash(a: Skeleton, b: Skeleton, *, same_field: bool) -> float:
    gap = distance(a, b)
    if same_field:
        return {0.5: 12, 1: 3, 1.5: 0.5}.get(gap, 0)

    return 1.0 if gap == 0.5 else 0


def build(seed: int = 7) -> dict[str, Skeleton]:
    """Simulated annealing over which skeleton each meaning gets."""
    rng = random.Random(seed)
    fields, seeds = read_fields(), read_seeds()
    meanings = list(fields)
    pool = [(f, m) for f in ONSETS for m in MEDIALS if (f, m) not in AVOID]
    rng.shuffle(pool)
    costs = {
        (a, b, same): clash(a, b, same_field=same)
        for a in pool
        for b in pool
        for same in (True, False)
    }
    slots: list[str | None] = [*meanings]
    slots += [None] * (len(pool) - len(meanings))
    wanted: dict[tuple[str, Skeleton], float] = {}
    for m, options in seeds.items():
        for s in options:
            coined = s.language == "coined"
            price = COINED_COST if coined else SEED_COST[s.member]
            key = (m, s.skeleton)
            wanted[key] = min(price, wanted.get(key, price))

    def cost_at(i: int, skip: int) -> float:
        meaning = slots[i]
        if meaning is None:
            return 0
        field = fields[meaning]
        total = wanted.get((meaning, pool[i]), UNSEEDED_COST)
        for j, other in enumerate(slots):
            if other is not None and j not in (i, skip):
                same = fields[other] == field
                total += costs[pool[i], pool[j], same]

        return total

    for step in range(STEPS):
        heat = START_HEAT * (END_HEAT / START_HEAT) ** (step / STEPS)
        i, j = rng.sample(range(len(pool)), 2)
        if rng.random() < 0.7:
            meaning = rng.choice(meanings)
            i = slots.index(meaning)
            options = seeds[meaning]
            if options:
                j = pool.index(rng.choice(options).skeleton)
        if i == j or (slots[i] is None and slots[j] is None):
            continue
        before = cost_at(i, j) + cost_at(j, i)
        slots[i], slots[j] = slots[j], slots[i]
        worse = cost_at(i, j) + cost_at(j, i) - before
        if worse > 0 and rng.random() >= math.exp(-worse / heat):
            slots[i], slots[j] = slots[j], slots[i]

    chosen = {m: pool[i] for i, m in enumerate(slots) if m}

    return {m: chosen[m] for m in meanings}


def report(roots: dict[str, Skeleton]) -> dict[str, float]:
    fields, seeds = read_fields(), read_seeds()
    near = [
        (a, b)
        for a, b in combinations(roots, 2)
        if distance(roots[a], roots[b]) == 0.5
    ]
    origin = {m: hook(m, roots[m], seeds) for m in roots}
    result: dict[str, float] = {
        "roots": len(roots),
        "with a real word behind them": sum(
            s is not None and s.language != "coined" for s in origin.values()
        ),
        "sound-alike pairs": len(near),
        "sound-alike pairs in one field": sum(
            fields[a] == fields[b] for a, b in near
        ),
    }
    for member in MEMBERS:
        result[member] = sum(
            s is not None and s.member == member for s in origin.values()
        )

    return result


def hook(
    meaning: str, skeleton: Skeleton, seeds: dict[str, list[Seed]]
) -> Seed | None:
    found = [s for s in seeds[meaning] if s.skeleton == skeleton]
    found.sort(key=lambda s: s.language == "coined")

    return found[0] if found else None


def write(seed: int) -> None:
    """Save the chosen roots with the word each one can be hung on."""
    roots, fields, seeds = build(seed), read_fields(), read_seeds()
    lines = ["root\tmeaning\tfield\thook\tlanguage\tmember"]
    for meaning, skeleton in roots.items():
        first, middle = skeleton
        found = hook(meaning, skeleton, seeds)
        origin = ("-", "coined", "-")
        if found:
            origin = (found.source, found.language, found.member)
        root = f"{first}a{middle}a"
        lines.append("\t".join((root, meaning, fields[meaning], *origin)))
    (LEXICON / "roots.tsv").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    write(12)
