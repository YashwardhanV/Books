from statistics import mean


def scores(
    gold: set[str], hits: list[str], k: int
) -> tuple[float, float]:
    if not gold or k < 1:
        raise ValueError(
            "need evidence and positive k"
        )
    top = hits[:k]
    recall = len(gold.intersection(top)) / len(gold)
    for rank, item in enumerate(top, start=1):
        if item in gold:
            return recall, 1 / rank
    return recall, 0.0


if __name__ == "__main__":
    rows = [
        scores({"a2", "b4"}, ["x", "a2", "y"], 3),
        scores({"a2"}, ["a2", "x", "y"], 3),
        scores({"c1"}, ["x", "y", "z"], 3),
    ]
    for column in zip(*rows, strict=True):
        print(f"{mean(column):.3f}")
