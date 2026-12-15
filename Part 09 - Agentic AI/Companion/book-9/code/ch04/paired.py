from collections import Counter
from typing import Literal

from pydantic import BaseModel, StrictBool


class Case(BaseModel):
    name: str
    kind: Literal["direct", "exception"]
    base: StrictBool
    trial: StrictBool


def fake() -> list[Case]:
    return [
        Case(
            name=str(i), kind=k, base=b, trial=t
        )
        for i, (k, b, t) in enumerate(
            [
                ("direct", True, True),
                ("direct", False, True),
                ("exception", True, False),
                ("direct", False, True),
                ("exception", False, False),
            ]
        )
    ]


def compare(rows: list[Case]) -> None:
    if not rows or len(
        {r.name for r in rows}
    ) != len(rows):
        raise ValueError("need unique cases")
    counts = Counter(
        (r.base, r.trial) for r in rows
    )
    print(
        "passes",
        sum(r.base for r in rows),
        "to",
        sum(r.trial for r in rows),
    )
    print(
        "wins",
        counts[False, True],
        "losses",
        counts[True, False],
    )
    for r in rows:
        if r.base and not r.trial:
            print("inspect", r.name, r.kind)


if __name__ == "__main__":
    compare(fake())
