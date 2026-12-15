"""Train a two-feature pairwise re-ranker on synthetic data."""

from math import exp, log1p

Pair = tuple[tuple[float, float], tuple[float, float]]


def fit(pairs: list[Pair], steps: int = 30) -> list[float]:
    weights = [1.0, 0.0]
    for _ in range(steps):
        for good, bad in pairs:
            delta = [a - b for a, b in zip(good, bad, strict=True)]
            margin = sum(
                a * b for a, b in zip(weights, delta, strict=True)
            )
            strength = exp(
                -max(margin, 0) - log1p(exp(-abs(margin)))
            )
            weights = [
                w + 0.1 * strength * d
                for w, d in zip(weights, delta, strict=True)
            ]
    return weights


if __name__ == "__main__":
    w = fit([((0.6, 1.0), (0.9, 0.0)), ((0.5, 1.0), (0.8, 0.0))])
    print([round(v, 3) for v in w])
    print("correct first", 0.55 * w[0] + w[1] > 0.95 * w[0])
