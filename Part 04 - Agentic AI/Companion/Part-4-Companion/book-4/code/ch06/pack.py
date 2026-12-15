from pydantic import BaseModel, PositiveInt


class Passage(BaseModel):
    key: str
    edition: int
    section: str
    cost: PositiveInt


def select(
    ranked: list[Passage], edition: int, budget: int, k: int
) -> list[str]:
    if budget < 0 or k < 1:
        raise ValueError("invalid limits")
    seen: set[str] = set()
    chosen: list[str] = []
    for p in ranked:
        if p.edition != edition or p.section in seen:
            continue
        if p.cost > budget:
            continue
        chosen.append(p.key)
        seen.add(p.section)
        budget -= p.cost
        if len(chosen) == k:
            break
    return chosen


if __name__ == "__main__":
    rows = [
        Passage(key=k, edition=e, section=s, cost=c)
        for k, e, s, c in [
            ("A", 1, "limits", 40),
            ("B", 2, "limits", 80),
            ("C", 2, "limits", 30),
            ("D", 2, "details", 90),
            ("E", 2, "exceptions", 40),
        ]
    ]
    print(select(rows, 2, 125, 3))
