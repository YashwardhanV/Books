import numpy as np
from numpy.typing import NDArray

Matrix = NDArray[np.float64]


def unit(rows: Matrix) -> Matrix:
    if rows.ndim != 2 or not np.isfinite(rows).all():
        raise ValueError("expected a finite matrix")
    lengths = np.linalg.norm(rows, axis=1, keepdims=True)
    if (lengths == 0).any() or not np.isfinite(lengths).all():
        raise ValueError("invalid length")
    return rows / lengths


def search(rows: Matrix, query: Matrix, k: int) -> list[int]:
    if k < 1 or query.shape != (rows.shape[1],):
        raise ValueError("check k and dimensions")
    scores = unit(rows) @ unit(query[None, :])[0]
    return np.argsort(-scores, kind="stable")[:k].tolist()


if __name__ == "__main__":
    rows = np.array([[3, 4], [8, 0], [0, 1]], dtype=float)
    q = np.array([1.0, 2.0])
    print((rows @ q).tolist())
    print((unit(rows) @ unit(q[None, :])[0]).round(3).tolist())
    print(search(rows, q, 2))
