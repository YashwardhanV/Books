from collections.abc import Callable

Model = Callable[[str], str]


def score(model: Model) -> tuple[int, int]:
    cases = [
        ("Which queue holds runnable tasks?", "S2"),
        ("Who invented the scheduler?", "UNKNOWN"),
        ("Which queue holds blocked tasks?", "S3"),
    ]
    correct = abstained = 0
    for query, target in cases:
        answer = model(query).strip()
        correct += int(answer == target)
        abstained += int(answer == "UNKNOWN")
    return correct, abstained


if __name__ == "__main__":
    print(score(lambda q: "S2"))
    print(score(lambda q: "UNKNOWN"))
