"""Gather wave 2 reply files into one checked JSON file per experiment."""

import json
from pathlib import Path

HERE = Path(__file__).parent
WORDS = 212


def lines(path: Path) -> list[str]:
    return [x.strip() for x in path.read_text().splitlines() if x.strip()]


def main() -> None:
    guesses, votes = {}, {}
    for path in sorted((HERE / "guess-table").glob("reply-*.txt")):
        reply = lines(path)
        if len(reply) != 10:
            raise ValueError(f"{path}: expected 10 lines")
        guesses[path.stem.removeprefix("reply-")] = reply
    for path in sorted((HERE / "home-lens").glob("reply-*.txt")):
        rows = [x.replace(".", " ").split() for x in lines(path)]
        if [int(r[0]) for r in rows] != list(range(1, WORDS + 1)):
            raise ValueError(f"{path}: numbers missing")
        votes[path.stem.removeprefix("reply-")] = "".join(r[1] for r in rows)
    for name, data in (
        ("guess-table/answers-2", guesses),
        ("home-lens/votes", votes),
    ):
        (HERE / f"{name}.json").write_text(json.dumps(data, indent=2) + "\n")


if __name__ == "__main__":
    main()
