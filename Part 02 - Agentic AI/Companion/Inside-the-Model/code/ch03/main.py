from pathlib import Path
from tempfile import TemporaryDirectory

import torch
from torch import Tensor, nn


class Net(nn.Module):
    def __init__(self) -> None:
        super().__init__()
        self.hidden = nn.Linear(2, 4)
        self.out = nn.Linear(4, 1)

    def forward(self, x: Tensor) -> Tensor:
        return self.out(torch.tanh(self.hidden(x)))


def fit(device: str = "cpu") -> None:
    torch.manual_seed(7)
    x = torch.tensor(
        [[0.0, 0.0], [0.0, 1.0], [1.0, 0.0], [1.0, 1.0]],
        device=device,
    )
    y = torch.tensor(
        [[0.0], [1.0], [1.0], [0.0]], device=device
    )
    model = Net().to(device)
    opt = torch.optim.Adam(model.parameters(), lr=0.05)
    criterion = nn.BCEWithLogitsLoss()
    model.train()
    for step in range(300):
        opt.zero_grad(set_to_none=True)
        loss = criterion(model(x), y)
        loss.backward()
        opt.step()
        if step in (0, 299):
            print(step, round(loss.item(), 4))
    with TemporaryDirectory() as folder:
        path = Path(folder) / "xor.pt"
        torch.save(model.state_dict(), path)
        other = Net()
        state = torch.load(
            path, map_location="cpu", weights_only=True
        )
        other.load_state_dict(state)
    model.eval()
    other.eval()
    with torch.no_grad():
        logits = other(x.cpu())
        torch.testing.assert_close(logits, model(x).cpu())
        print((logits > 0).int().flatten().tolist())


if __name__ == "__main__":
    torch.set_num_threads(1)
    fit()
