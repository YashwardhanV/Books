import sys
from pathlib import Path

import torch
from model import generate, train


def run(path: Path) -> None:
    raw = path.read_text(encoding="utf-8")
    cut = len(raw) * 4 // 5
    chars = sorted(set(raw[:cut]))
    index = {c: i for i, c in enumerate(chars)}
    unknown = len(chars)

    def ids(s: str) -> torch.Tensor:
        return torch.tensor([index.get(c, unknown) for c in s])

    a, b = ids(raw[:cut]), ids(raw[cut:])
    print("split", len(a), len(b), "vocab", unknown + 1)
    print("unseen", int((b == unknown).sum()))
    net = train(unknown + 1, a, b)
    print(
        "parameters", sum(p.numel() for p in net.parameters())
    )
    out = generate(net, a[:4].tolist(), 96)
    chars.append("�")
    print("".join(chars[i] for i in out))


if __name__ == "__main__":
    torch.set_num_threads(1)
    default = Path(__file__).with_name("os.txt")
    run(Path(sys.argv[1]) if len(sys.argv) > 1 else default)
