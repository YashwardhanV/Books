import numpy as np
from numpy.typing import NDArray

type A = NDArray[np.float64]
x = np.array([[0.0, 0.0], [0.0, 1.0], [1.0, 0.0], [1.0, 1.0]])
y = np.array([[0.0], [1.0], [1.0], [0.0]])
rng = np.random.default_rng(7)
w = rng.normal(size=(2, 4))
b = np.zeros((1, 4))
v = rng.normal(size=(4, 1))
c = np.zeros((1, 1))


def forward() -> tuple[A, A, float]:
    h = np.tanh(x @ w + b)
    z = h @ v + c
    loss = np.mean(np.logaddexp(0, z) - y * z)
    return h, 1 / (1 + np.exp(-z)), float(loss)


def gradients() -> tuple[A, A, A, A]:
    h, p, _ = forward()
    dz = (p - y) / len(x)
    dh = (dz @ v.T) * (1 - h**2)
    dw, db = x.T @ dh, dh.sum(0, keepdims=True)
    dv, dc = h.T @ dz, dz.sum(0, keepdims=True)
    return dw, db, dv, dc


if __name__ == "__main__":
    eps = 1e-5
    old = w[0, 0]
    w[0, 0] = old + eps
    hi = forward()[2]
    w[0, 0] = old - eps
    lo = forward()[2]
    w[0, 0] = old
    slope = (hi - lo) / (2 * eps)
    print(f"numeric {slope:.6f}")
    print(f"manual  {gradients()[0][0, 0]:.6f}")
    for step in range(1001):
        if step in (0, 100, 1000):
            print(step, round(forward()[2], 4))
        if step < 1000:
            for a, g in zip((w, b, v, c), gradients()):
                a -= 0.5 * g
    print(forward()[1].ravel().round(3))
