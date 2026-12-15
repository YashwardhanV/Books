"""Synthetic observations only. Run from any directory."""

import csv
from pathlib import Path


def main() -> None:
    with Path(__file__).with_name("timing.csv").open() as stream:
        rows = list(csv.DictReader(stream))
    if len(rows) != 40 or len({r["task"] for r in rows}) != 40:
        raise ValueError("expected 40 unique pairs")
    hits: dict[str, set[str]] = {}
    for label in ("current", "bookmark", "card"):
        wins = set()
        correct = 0
        for r in rows:
            seconds = int(r[label + "_s"])
            flag = int(r[label + "_ok"])
            if seconds < 0 or flag not in (0, 1):
                raise ValueError(r["task"])
            correct += flag
            if flag and seconds <= 120:
                wins.add(r["task"])
        hits[label] = wins
        print(label, len(wins), correct)
    new = hits["card"]
    old = hits["bookmark"]
    print(
        "both, gained, lost, neither",
        len(new & old),
        len(new - old),
        len(old - new),
        len(rows) - len(new | old),
    )


if __name__ == "__main__":
    main()
