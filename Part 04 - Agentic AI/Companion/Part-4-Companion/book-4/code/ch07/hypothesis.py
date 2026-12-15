import numpy as np


def retrieve(
    rows: np.ndarray, query: np.ndarray, draft: np.ndarray
) -> list[int]:
    lists = []
    for v in (query, draft):
        scores = rows @ v
        lists.append(np.argsort(-scores, kind="stable")[:2])
    weights = np.zeros(len(rows))
    for ranking in lists:
        for rank, idx in enumerate(ranking, 1):
            weights[idx] += 1 / (60 + rank)
    return np.argsort(-weights, kind="stable")[:2].tolist()


if __name__ == "__main__":
    docs = [
        "How to retry a task.",
        "E_17 requires a manual restart.",
        "Recovery after a restart.",
    ]
    matrix = np.eye(3)
    q = np.array([0.8, 0.6, 0.0])
    h = np.array([0.0, 0.6, 0.8])
    print(retrieve(matrix, q, h))
    print(docs[retrieve(matrix, q, h)[0]])
