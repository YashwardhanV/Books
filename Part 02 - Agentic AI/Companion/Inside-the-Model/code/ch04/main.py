import numpy as np
from numpy.typing import NDArray

type A = NDArray[np.float64]


def attend(q: A, k: A, v: A) -> tuple[A, A]:
    scores = (q @ k.T) / np.sqrt(q.shape[-1])
    future = np.triu(np.ones_like(scores, dtype=bool), 1)
    scores[future] = -np.inf
    ex = np.exp(scores - scores.max(axis=1, keepdims=True))
    weights = ex / ex.sum(axis=1, keepdims=True)
    return weights, weights @ v


if __name__ == "__main__":
    x = np.array([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]])
    v = np.array([[2.0], [6.0], [10.0]])
    a, out = attend(x, x, v)
    print(a.round(3))
    print(out.round(3))
    x[2] = [-8.0, 5.0]
    v[2] = [-100.0]
    np.testing.assert_allclose(attend(x, x, v)[1][:2], out[:2])
    print("prefix unchanged")
