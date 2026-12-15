import math
import random


def distribution(
    z: list[float], temp: float, k: int, p: float
) -> dict[int, float]:
    if not z or not all(map(math.isfinite, z)):
        raise ValueError("need finite logits")
    if not math.isfinite(temp) or temp <= 0:
        raise ValueError("temperature must be positive")
    if not 1 <= k <= len(z) or not 0 < p <= 1:
        raise ValueError("invalid filter")
    ids = sorted(range(len(z)), key=z.__getitem__, reverse=True)
    top = ids[:k]
    w = [math.exp((z[i] - z[top[0]]) / temp) for i in top]
    threshold = p * sum(w)
    keep: dict[int, float] = {}
    mass = 0.0
    for i, weight in zip(top, w):
        keep[i] = weight
        mass += weight
        if mass >= threshold:
            break
    return {i: weight / mass for i, weight in keep.items()}


if __name__ == "__main__":
    z = [math.log(x) for x in (50, 30, 15, 5)]
    rng = random.Random(7)
    print("greedy", max(range(len(z)), key=z.__getitem__))
    for t, k, p in [(1, 4, 1.0), (0.5, 4, 1.0), (1, 3, 0.8)]:
        d = distribution(z, t, k, p)
        print({i: round(x, 3) for i, x in d.items()})
        print(rng.choices(list(d), list(d.values()), k=6))
