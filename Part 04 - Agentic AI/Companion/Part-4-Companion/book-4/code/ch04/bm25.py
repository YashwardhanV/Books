import math
import re
from collections import Counter


def terms(text: str) -> list[str]:
    return re.findall(r"[a-z0-9_]+", text.lower())


def rank(docs: list[str], query: str) -> list[tuple[int, float]]:
    rows = [Counter(terms(d)) for d in docs]
    n = len(rows)
    avg = sum(r.total() for r in rows) / n if n else 0
    if not avg:
        return []
    scores: list[tuple[int, float]] = []
    k, b = 1.2, 0.75
    for i, row in enumerate(rows):
        score = 0.0
        penalty = k * (1 - b + b * row.total() / avg)
        for term in sorted(set(terms(query))):
            df = sum(term in r for r in rows)
            weight = math.log1p((n - df + 0.5) / (df + 0.5))
            freq = row[term]
            score += weight * freq * (k + 1) / (freq + penalty)
        if score:
            scores.append((i, round(score, 6)))
    return sorted(scores, key=lambda pair: -pair[1])


if __name__ == "__main__":
    docs = [
        "retry retry retry retry",
        "retry after E_17",
        "restart after timeout",
    ]
    print(rank(docs, "retry E_17"))
