import math
import sys
from pathlib import Path

import torch
from bpe import Pair, encode, learn, pieces
from model import GPT, T, generate, train
from torch.nn import functional as F


@torch.no_grad()
def evaluate(
    net: GPT,
    train_ids: torch.Tensor,
    valid: torch.Tensor,
    byte_count: int,
) -> tuple[float, float]:
    carry = train_ids[-T:]
    stream = torch.cat([carry, valid])
    total = 0.0
    windows = stream.unfold(0, T + 1, 1)
    for rows in windows.split(64):
        logits = net(rows[:, :-1])[:, -1]
        total += F.cross_entropy(
            logits, rows[:, -1], reduction="sum"
        ).item()
    return total / len(valid), total / (
        byte_count * math.log(2)
    )


def experiment(path: Path, merges: int) -> None:
    raw = path.read_text(encoding="utf-8")
    cut = len(raw) * 4 // 5
    left, right = raw[:cut], raw[cut:]
    rules = learn(left, merges)
    a = torch.tensor(encode(left, rules))
    b = torch.tensor(encode(right, rules))
    size = 256 + len(rules)
    print("sizes", len(a), len(b), size)
    net = train(size, a, b)
    result = evaluate(net, a, b, len(right.encode()))
    print("nats/id {:.3f} bits/byte {:.3f}".format(*result))
    dest = Path(f"tiny-{merges}.pt")
    torch.save(
        {"rules": rules, "state": net.state_dict()}, dest
    )
    saved = torch.load(
        dest, map_location="cpu", weights_only=True
    )
    pairs: list[Pair] = saved["rules"]
    restored = GPT(256 + len(pairs))
    restored.load_state_dict(saved["state"])
    restored.eval()
    probe = a[:T].unsqueeze(0)
    with torch.no_grad():
        torch.testing.assert_close(net(probe), restored(probe))
    ids = generate(restored, encode("The ", pairs), 50)
    table = pieces(pairs)
    data = b"".join(table[i] for i in ids)
    print(repr(data.decode(errors="replace")))


if __name__ == "__main__":
    torch.set_num_threads(1)
    default = Path(__file__).with_name("os.txt")
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else default
    for limit in (0, 64):
        experiment(path, limit)
