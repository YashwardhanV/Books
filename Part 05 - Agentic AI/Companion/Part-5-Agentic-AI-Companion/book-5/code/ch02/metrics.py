from math import sqrt


def wilson(x: int, n: int) -> tuple[float, float]:
    if not 0 <= x <= n or n == 0:
        raise ValueError("need counts")
    z = 1.96
    p = x / n
    d = 1 + z**2 / n
    c = (p + z**2 / (2 * n)) / d
    h = (
        z
        * sqrt(p * (1 - p) / n + z**2 / (4 * n**2))
        / d
    )
    return c - h, c + h


if __name__ == "__main__":
    tp, fp, fn, tn = 32, 4, 6, 8
    n = tp + fp + fn + tn
    print(f"accuracy {(tp + tn) / n:.3f}")
    print(f"precision {tp / (tp + fp):.3f}")
    print(f"recall {tp / (tp + fn):.3f}")
    print(f"F1 {2 * tp / (2 * tp + fp + fn):.3f}")
    lo, hi = wilson(tp + tn, n)
    print(f"95% {lo:.3f} to {hi:.3f}")
