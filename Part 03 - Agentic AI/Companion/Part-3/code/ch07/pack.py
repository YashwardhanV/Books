from dataclasses import dataclass


@dataclass(frozen=True)
class Section:
    key: str
    cost: int
    score: int


def select(
    pool: list[Section],
    window: int,
    fixed: int,
    reserve: int,
) -> list[str]:
    left = window - fixed - reserve
    if min(fixed, reserve, left) < 0:
        raise ValueError("fixed costs exceed window")
    if len({s.key for s in pool}) != len(pool):
        raise ValueError("repeated ID")
    kept = []
    for s in sorted(
        pool, key=lambda s: (-s.score, s.key)
    ):
        if s.cost <= 0:
            raise ValueError("bad count")
        if s.score > 0 and s.cost <= left:
            left -= s.cost
            kept.append(s.key)
    return kept


if __name__ == "__main__":
    pool = [
        Section("S1", 700, 7),
        Section("S2", 600, 10),
        Section("S3", 320, 6),
        Section("S4", 180, 3),
    ]
    print(select(pool, 2048, 436, 512))
