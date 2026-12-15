import numpy as np
from numpy.typing import NDArray


def reconstruct(
    x: NDArray[np.float64], bits: int
) -> NDArray[np.float64]:
    q = 2 ** (bits - 1) - 1
    scale = np.max(np.abs(x)) / q
    if scale == 0:
        return x.copy()
    return np.clip(np.rint(x / scale), -q, q) * scale


x = np.array([0.12, -0.26, 0.52, 2.8])
for bits in (4, 8):
    y = reconstruct(x, bits)
    print(
        bits, y.round(3), round(float(np.abs(x - y).mean()), 4)
    )
