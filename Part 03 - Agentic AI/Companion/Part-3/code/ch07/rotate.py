from collections.abc import Callable


def moves(
    keys: list[str], target: str
) -> list[list[str]]:
    if keys.count(target) != 1 or len(keys) < 3:
        raise ValueError(
            "need one target and two distractors"
        )
    rest = keys.copy()
    rest.remove(target)
    positions = [0, len(keys) // 2, len(rest)]
    return [
        rest[:i] + [target] + rest[i:]
        for i in positions
    ]


def probe(
    read: Callable[[list[str]], str],
) -> list[int]:
    rows = moves(["S1", "S2", "S3", "S4", "S5"], "S2")
    return [int(read(row) == "S2") for row in rows]


if __name__ == "__main__":
    print(probe(lambda row: row[0]))
    print(probe(lambda row: row[-1]))
