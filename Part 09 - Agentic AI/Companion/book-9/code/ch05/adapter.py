from collections.abc import Sequence

Vector = Sequence[float]


def dot(a: Vector, b: Vector) -> float:
    return sum(
        x * y for x, y in zip(a, b, strict=True)
    )


def fake(x: Vector) -> list[float]:
    return [
        dot(row, x)
        for row in [[1, 0, 0], [0, 1, 0]]
    ]


def adapt(
    x: Vector, scale: float
) -> list[float]:
    a = [1, 0, -1]
    b = [0.5, -0.5]
    z = dot(a, x)
    return [
        y + scale * w * z
        for y, w in zip(fake(x), b, strict=True)
    ]


def mask(
    prompt: list[int], answer: list[int]
) -> list[int]:
    if not prompt or not answer:
        raise ValueError("empty training field")
    return [-100] * len(prompt) + answer


if __name__ == "__main__":
    print(adapt([3, 2, 1], 1.0))
    print(mask([8, 4, 5], [3, 9]))
