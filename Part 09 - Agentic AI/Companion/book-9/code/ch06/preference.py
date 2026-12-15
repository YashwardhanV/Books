from math import exp, log1p


def fake() -> tuple[float, float]:
    return -4.0, -6.0


def loss(
    policy: tuple[float, float],
    reference: tuple[float, float],
    beta: float,
) -> float:
    if beta <= 0:
        raise ValueError("beta must be positive")
    chosen, rejected = policy
    old_chosen, old_rejected = reference
    gap = beta * (
        (chosen - rejected)
        - (old_chosen - old_rejected)
    )
    return max(-gap, 0) + log1p(exp(-abs(gap)))


if __name__ == "__main__":
    ref = fake()
    for pair in [
        ref,
        (-3.0, -7.0),
        (-6.0, -6.0),
    ]:
        print(f"{loss(pair, ref, 0.5):.4f}")
