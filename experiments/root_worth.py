"""How much evidence is there for each root?

    root_worth.py standins FILE    check a file of stand-ins
    root_worth.py builds FILE      check a file of attempts at missing words
    root_worth.py outside DIR      reduce the outside data to outside.tsv
    root_worth.py gaps             score the attempts at missing words
    root_worth.py score            rank the roots and find what is missing

DIR holds the CLDF files of WOLD in `wold/` and Concepticon's
`concepticondata` folder in `concepticon/`.
"""

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

from completeness import WRITERS as TRANSLATORS
from completeness import table, translations

from conlang.gloss import roots
from conlang.words import classify, read, skeleton

HERE = Path(__file__).parent / "root-worth"
LEXICON = Path(__file__).parent.parent / "lexicon"
WRITERS = ("terra", "kimi")
READERS = ("luna", "haiku", "hydrogen")
LANGUAGES = 41
HUES = {"para", "falya", "talsa", "nala", "larma"}
IGNORE = set("the be to of and or is more than side feeling at by".split())
IGNORE |= set("between hue".split())


def parts(nulsa: str) -> set[str]:
    """The consonants of every root in a text."""
    return {
        skeleton(root)
        for word in read(nulsa)
        if word.kind == "word"
        for root in word.roots
    }


def standins(path: Path) -> bool:
    """Check that no stand-in uses the root it replaces, or names it."""
    meanings = {
        row["root"]: row["meaning"] for row in table(LEXICON / "roots.tsv")
    }
    rows = table(path)
    given = {row["root"] for row in rows}
    found = [f"{root}: no row" for root in meanings if root not in given]
    for row in rows:
        root = row["root"]
        if root not in meanings:
            found.append(f"{root}: not a published root")
            continue
        try:
            used = parts(row["standin"])
        except ValueError as error:
            found.append(f"{root}: {error}")
            continue
        if not used or used - roots().keys():
            found.append(f"{root}: uses something that is not a root")
        if skeleton(root) in used:
            found.append(f"{root}: uses the root itself")
        named = set(re.findall(r"\w+", meanings[root].lower())) - IGNORE
        told = named & set(re.findall(r"\w+", row["literal"].lower()))
        if told:
            found.append(f"{root}: the literal line gives it away: {told}")
    print("\n".join(found) if found else f"ok, {len(rows)} rows")

    return not found


def builds(path: Path) -> bool:
    """Check the attempts to say what has no word yet."""
    wanted = [row["meaning"] for row in table(HERE / "gaps.tsv")]
    rows = table(path)
    found = [
        f"{m}: no row" for m in wanted if m not in {r["meaning"] for r in rows}
    ]
    for row in rows:
        try:
            used = parts(row["standin"])
        except ValueError as error:
            found.append(f"{row['meaning']}: {error}")
            continue
        if not used or used - roots().keys():
            found.append(f"{row['meaning']}: uses something not a root")
        named = set(re.findall(r"\w+", row["meaning"])) - IGNORE
        named -= {"a", "something", "much"}
        told = named & set(re.findall(r"\w+", row["literal"].lower()))
        if told:
            found.append(f"{row['meaning']}: the literal line has {told}")
    print("\n".join(found) if found else f"ok, {len(rows)} rows")

    return not found


def comma(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as file:
        return list(csv.DictReader(file))


def outside(folder: Path) -> None:
    """One row for each meaning in WOLD or in a list of basic words."""
    lists = folder / "concepticon"
    basic = {
        row["ID"]
        for row in table(lists / "conceptlists.tsv")
        if "basic" in row["TAGS"]
    }
    compilers = defaultdict(set)
    for name in basic:
        path = lists / "conceptlists" / f"{name}.tsv"
        for row in table(path) if path.exists() else []:
            if row.get("CONCEPTICON_ID"):
                compilers[row["CONCEPTICON_ID"]].add(name.split("-")[0])
    family = {
        row["ID"]: row["Family"]
        for row in comma(folder / "wold" / "languages.csv")
    }
    words = defaultdict(lambda: defaultdict(set))
    for row in comma(folder / "wold" / "forms.csv"):
        words[row["Parameter_ID"]][row["Language_ID"]].add(
            row["Analyzability"]
        )
    whole = Counter(family.values())
    rows = {}
    for row in comma(folder / "wold" / "parameters.csv"):
        if row["Core_list"] != "yes":
            continue
        said = words[row["ID"]]
        plain = [
            code for code, kinds in said.items() if "unanalyzable" in kinds
        ]
        share = sum(1 / whole[family[code]] for code in plain) / len(whole)
        rows[f"w{row['ID']}"] = {
            "concepticon": row["Concepticon_ID"],
            "meaning": row["Name"].removeprefix("the "),
            "field": row["Semantic_field"],
            "said": len(said),
            "plain": len(plain),
            "by_family": f"{share:.2f}",
            "lists": len(compilers.get(row["Concepticon_ID"], ())),
        }
    known = {row["concepticon"] for row in rows.values()}
    for row in table(lists / "concepticon.tsv"):
        count = len(compilers[row["ID"]])
        if row["ID"] not in known and count >= 3:
            rows[f"c{row['ID']}"] = {
                "concepticon": row["ID"],
                "meaning": row["GLOSS"].lower(),
                "field": row["SEMANTICFIELD"],
                "said": "", "plain": "", "by_family": "",
                "lists": count,
            }  # fmt: skip
    mapped = {
        number
        for row in table(HERE / "concepts.tsv")
        for number in row["concepticon"].split(";")
        if number
    }
    names = {r["ID"]: r for r in table(lists / "concepticon.tsv")}
    have = {row["concepticon"] for row in rows.values()}
    for number in sorted(mapped - have):
        rows[f"c{number}"] = {
            "concepticon": number,
            "meaning": names[number]["GLOSS"].lower(),
            "field": names[number]["SEMANTICFIELD"],
            "said": "", "plain": "", "by_family": "",
            "lists": len(compilers[number]),
        }  # fmt: skip
    with (HERE / "outside.tsv").open("w", newline="") as file:
        out = csv.DictWriter(
            file, list(rows["w1-1"]), delimiter="\t", lineterminator="\n"
        )
        out.writeheader()
        out.writerows(rows.values())
    authors = {name.split("-")[0] for name in basic}
    print(f"{len(rows)} meanings, {len(basic)} lists, {len(authors)} authors")


def plain(text: str) -> str:
    """A word without its ending, so that "sleeping" matches "sleep"."""
    word = re.sub(r"[^a-z ]", "", text.lower().removeprefix("to ")).strip()

    return re.sub(r"(ing|ed|es|s|e|ness)$", "", word)


def guessed() -> dict[tuple[str, str], int]:
    """How many of three newcomers got each stand-in, by writer and root."""
    key = json.loads((HERE / "guess-key.json").read_text())
    pairs = json.loads((HERE / "match-key.json").read_text())
    judges = [table(HERE / f"match-{name}.tsv") for name in ("glm", "terra")]
    yes = {
        tuple(pairs[a["key"]])
        for a, b in zip(*judges, strict=True)
        if a["match"] == b["match"] == "yes"
    }
    meanings = {
        row["root"]: row["meaning"] for row in table(LEXICON / "roots.tsv")
    } | {
        row["word"]: row["meaning"] for row in table(LEXICON / "compounds.tsv")
    }
    asked = {tuple(pair) for pair in pairs.values()}
    got = Counter()
    for writer in WRITERS:
        for reader in READERS:
            for row in table(HERE / f"guess-{writer}-{reader}.tsv"):
                who, word = key[row["key"]]
                pair = (meanings[word], row["guess"].lower().strip())
                # A pair nobody had to judge was an exact match.
                got[who, word] += pair in yes or pair not in asked

    # Their English line promised more than the Nulsa says.
    for row in table(HERE / "void.tsv"):
        del got[row["writer"], row["root"]]

    return got


def gaps() -> list[dict]:
    """How many of three newcomers got each attempt at a missing word."""
    key = json.loads((HERE / "gap-key.json").read_text())
    pairs = json.loads((HERE / "gap-match-key.json").read_text())
    judges = [table(HERE / f"gap-match-{n}.tsv") for n in ("terra", "haiku")]
    yes = {
        tuple(pairs[a["key"]])
        for a, b in zip(*judges, strict=True)
        if a["match"] == b["match"] == "yes"
    }
    asked = {tuple(pair) for pair in pairs.values()}
    known = {r["word"]: r["meaning"] for r in table(LEXICON / "compounds.tsv")}
    got, guesses = Counter(), defaultdict(list)
    for writer in ("sol", "sonnet"):
        for reader in READERS:
            for row in table(HERE / f"gap-{writer}-{reader}.tsv"):
                who, word = key[row["key"]]
                guess = row["guess"].lower().strip()
                pair = (known.get(word, word), guess)
                got[who, word] += pair in yes or pair not in asked
                guesses[who, word].append(guess)
    rows = []
    for writer in ("sol", "sonnet"):
        for row in table(HERE / f"builds-{writer}.tsv"):
            who = (writer, row["meaning"])
            rows.append(
                {
                    "meaning": row["meaning"],
                    "standin": row["standin"],
                    "literal": row["literal"],
                    "got": got[who],
                    "guesses": ", ".join(guesses[who]),
                    "writer": writer,
                }
            )
    wanted = [row["meaning"] for row in table(HERE / "gaps.tsv")]
    rows.sort(key=lambda r: (wanted.index(r["meaning"]), -r["got"]))
    control = [n for (who, _), n in got.items() if who == "control"]
    print(f"controls: {sum(control)} of {len(control) * 3} right")

    return rows


def ranks(values: dict[str, float | None]) -> dict[str, float | None]:
    """Percentiles from 0 to 100. Ties share the middle of their range."""
    known = sorted(v for v in values.values() if v is not None)
    size = len(known) - 1

    return {
        root: None
        if value is None
        else 100 * (known.index(value) + known.count(value) / 2 - 0.5) / size
        for root, value in values.items()
    }


def mean(values: list[float | None]) -> float | None:
    known = [value for value in values if value is not None]

    return sum(known) / len(known) if known else None


def evidence() -> list[dict]:
    """Everything we know about each root, strongest first."""
    lexicon = table(LEXICON / "roots.tsv")
    numbers = {
        row["root"]: list(filter(None, row["concepticon"].split(";")))
        for row in table(HERE / "concepts.tsv")
    }
    abroad = {row["concepticon"]: row for row in table(HERE / "outside.tsv")}
    texts = {writer: translations(writer) for writer in TRANSLATORS}
    # The lexicon as it was during the test, without the words that it added.
    listed = {
        row["word"]
        for row in table(LEXICON / "compounds.tsv")
        if not {"sol", "sonnet"} & set(row["member"].split(", "))
    }
    use = Counter()
    built = defaultdict(set)
    for rows in texts.values():
        for row in rows.values():
            use.update(parts(row["nulsa"]))
            for word in re.findall(r"[A-Za-z]+", row["nulsa"]):
                base = f"{word[:-1]}a"
                if classify(word).kind != "word" or base in listed:
                    continue
                made = classify(word).roots
                for root in made if len(made) > 1 else ():
                    built[skeleton(root)].add(base)
    old = Counter(part for word in listed for part in parts(word))
    got = guessed()
    given = {
        (writer, row["root"]): row
        for writer in WRITERS
        for row in table(HERE / f"standins-{writer}.tsv")
    }
    raw = []
    for row in lexicon:
        root, bones = row["root"], skeleton(row["root"])
        found = [abroad[n] for n in numbers[root] if n in abroad]
        world = [int(f["plain"]) for f in found if f["plain"]]
        # Both stand-ins can be void. Then there is no evidence either way.
        fair = [w for w in WRITERS if (w, root) in got]
        writer = max(fair, key=lambda w: got[w, root], default="")
        best = given.get((writer, root), {})
        raw.append(
            {
                "root": root,
                "meaning": row["meaning"],
                "field": row["field"],
                "world": max(world, default=None),
                "lists": max((int(f["lists"]) for f in found), default=None),
                "use": use[bones],
                "building": len(built[bones]),
                "listed": old[bones],
                "missed": len(READERS) - got[writer, root] if writer else None,
                "standin": best.get("standin", ""),
                "literal": best.get("literal", ""),
                "loses": best.get("loses", ""),
            }
        )
    columns = {
        name: ranks({r["root"]: r[name] for r in raw})
        for name in ("world", "lists", "use", "building", "missed")
    }
    for row in raw:
        root = row["root"]
        four = {
            "outside": mean([columns[n][root] for n in ("world", "lists")]),
            "use": columns["use"][root],
            "building": columns["building"][root],
            "missed": columns["missed"][root],
        }
        row["score"] = mean(list(four.values()))
        row["without"] = {
            gone: mean([v for n, v in four.items() if n != gone])
            for gone in four
        }
    raw.sort(key=lambda r: -r["score"])
    orders = [
        [r["root"] for r in sorted(raw, key=lambda r: -r["without"][gone])]
        for gone in ("outside", "use", "building", "missed")
    ]
    for place, row in enumerate(raw, 1):
        places = [order.index(row["root"]) + 1 for order in orders]
        row["place"] = place
        row["low"], row["high"] = min(places), max(places)

    return raw


def removable(rows: list[dict]) -> list[str]:
    """Roots that could all go at once, weakest first.

    A root can go if at least two of three newcomers got its stand-in, and
    if that stand-in needs no root that has gone.
    """
    gone, needed = [], set()
    for row in reversed(rows):
        uses = parts(row["standin"])
        bones = skeleton(row["root"])
        if row["missed"] is None or row["missed"] > 1 or bones in needed:
            continue
        if uses & {skeleton(root) for root in gone}:
            continue
        gone.append(row["root"])
        needed |= uses

    return gone


def show_gaps() -> None:
    rows = gaps()
    with (HERE / "gap-results.tsv").open("w", newline="") as file:
        out = csv.DictWriter(
            file, list(rows[0]), delimiter="\t", lineterminator="\n"
        )
        out.writeheader()
        out.writerows(rows)
    best = Counter()
    for row in rows:
        best[row["meaning"]] = max(best[row["meaning"]], row["got"])
    failed = [m for m, n in best.items() if n < 2]
    print(f"{len(best) - len(failed)} of {len(best)} can be built")
    print("cannot:", "; ".join(failed))


def score() -> None:
    rows = evidence()
    names = [
        "place", "root", "meaning", "score", "low", "high", "world", "lists",
        "use", "building", "listed", "missed", "standin", "literal", "loses",
    ]  # fmt: skip
    with (HERE / "ranking.tsv").open("w", newline="") as file:
        out = csv.DictWriter(
            file, names, delimiter="\t", lineterminator="\n",
            extrasaction="ignore",
        )  # fmt: skip
        out.writeheader()
        out.writerows(row | {"score": round(row["score"])} for row in rows)
    show = (
        "{place:>4} {root:8} {meaning:30.30} {score:3.0f} {low:>3}-{high:<3}"
    )
    show += " {world!s:>4} {lists!s:>4} {use:>4} {building:>3} {missed!s:>4} "
    show += "{literal}"
    for row in [*rows[:30], *rows[-60:]]:
        print(show.format(**row))
    got = guessed()
    control = [n for (who, _), n in got.items() if who == "control"]
    print(f"controls: {sum(control)} of {30 * len(READERS)} guesses right")
    for writer in WRITERS:
        total = sum(n for (who, _), n in got.items() if who == writer)
        print(f"{writer}: {total} of {230 * len(READERS)} guesses right")
    gone = removable(rows)
    print(f"{len(gone)} roots could go together: {' '.join(gone)}")
    opposites = [
        r["root"]
        for r in rows
        if "tarsa" in r["standin"] and r["missed"] in (0, 1)
    ]
    print(f"{len(opposites)} of the understood stand-ins are opposites")


if __name__ == "__main__":
    match sys.argv[1:]:
        case ["standins", path]:
            sys.exit(not standins(Path(path)))
        case ["builds", path]:
            sys.exit(not builds(Path(path)))
        case ["outside", folder]:
            outside(Path(folder))
        case ["gaps"]:
            show_gaps()
        case ["score"]:
            score()
        case _:
            sys.exit(__doc__)
