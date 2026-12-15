from collections import defaultdict
from typing import Protocol


def fuse(lists: list[list[str]], constant: int = 60) -> list[str]:
    if constant < 1:
        raise ValueError("use a positive constant")
    scores: dict[str, float] = defaultdict(float)
    for ranking in lists:
        unique = dict.fromkeys(ranking)
        for pos, key in enumerate(unique, start=1):
            scores[key] += 1 / (constant + pos)
    return sorted(scores, key=lambda key: (-scores[key], key))


class Scorer(Protocol):
    def predict(
        self, pairs: list[tuple[str, str]]
    ) -> list[float]: ...


class FakeScorer:
    def predict(self, pairs: list[tuple[str, str]]) -> list[float]:
        return [float("E_17" in text) for _, text in pairs]


def rerank(
    query: str,
    ids: list[str],
    docs: dict[str, str],
    model: Scorer,
) -> list[str]:
    scores = model.predict([(query, docs[i]) for i in ids])
    rows = zip(ids, scores, strict=True)
    return [k for k, _ in sorted(rows, key=lambda r: -r[1])]


if __name__ == "__main__":
    docs = {
        "A": "Retries consume time.",
        "B": "Count attempts before retrying.",
        "C": "E_17 requires a manual restart.",
    }
    pool = fuse([["A", "B"], ["C", "B"]])
    print(pool)
    print(rerank("What about E_17?", pool, docs, FakeScorer()))
