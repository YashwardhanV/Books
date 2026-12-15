import numpy as np
import torch

a = np.array([2.0], dtype=np.float32)
view = torch.from_numpy(a)
copy = torch.tensor(a)
a[0] = 3
print(view.item(), copy.item())
w = torch.tensor(2.0, requires_grad=True)
for _ in range(2):
    loss = (3 * w - 1) ** 2
    loss.backward()
    assert w.grad is not None
    print(w.grad.item())
