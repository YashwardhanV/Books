from math import comb
from statistics import mean, stdev


def exact(wins: int, losses: int) -> float:
    n = wins + losses
    if min(wins, losses) < 0:
        raise ValueError("negative count")
    tail = range(min(wins, losses) + 1)
    return min(
        1.0, 2 * sum(comb(n, i) for i in tail) / 2**n
    )


if __name__ == "__main__":
    before = [1] * 40 + [0] * 10
    after = [1] * 38 + [0] * 2 + [1] * 5 + [0] * 5
    delta = [
        b - a
        for a, b in zip(before, after, strict=True)
    ]
    w, lost = delta.count(1), delta.count(-1)
    print(
        f"{w} wins, {lost} losses, change {mean(delta):+.1%}"
    )
    print(f"two-sided p {exact(w, lost):.4f}")
    rates = [0.86, 0.82, 0.84]
    print(
        f"run mean {mean(rates):.2f}, sd {stdev(rates):.2f}"
    )
