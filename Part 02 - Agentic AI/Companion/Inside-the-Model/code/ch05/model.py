import math

import torch
from torch import Tensor, nn
from torch.nn import functional as F

T, D, H = 32, 48, 3


class Attention(nn.Module):
    def __init__(self) -> None:
        super().__init__()
        self.qkv = nn.Linear(D, 3 * D)
        self.mix = nn.Linear(D, D)
        mask = torch.ones(T, T, dtype=torch.bool).tril()
        self.register_buffer("allowed", mask)

    def forward(self, x: Tensor) -> Tensor:
        b, t, d = x.shape
        packed = self.qkv(x).view(b, t, 3, H, d // H)
        q, k, v = packed.permute(2, 0, 3, 1, 4).unbind(0)
        s = q @ k.transpose(-2, -1) / math.sqrt(d // H)
        s = s.masked_fill(~self.allowed[:t, :t], -torch.inf)
        r = s.softmax(-1) @ v
        return self.mix(r.transpose(1, 2).reshape(b, t, d))


class Block(nn.Module):
    def __init__(self) -> None:
        super().__init__()
        self.n1 = nn.LayerNorm(D)
        self.n2 = nn.LayerNorm(D)
        self.attn = Attention()
        self.ff = nn.Sequential(
            nn.Linear(D, 4 * D), nn.GELU(), nn.Linear(4 * D, D)
        )

    def forward(self, x: Tensor) -> Tensor:
        x = x + self.attn(self.n1(x))
        return x + self.ff(self.n2(x))


class GPT(nn.Module):
    def __init__(self, size: int) -> None:
        super().__init__()
        self.tok = nn.Embedding(size, D)
        self.pos = nn.Embedding(T, D)
        self.blocks = nn.Sequential(Block(), Block())
        self.norm = nn.LayerNorm(D)
        self.head = nn.Linear(D, size)

    def forward(self, ids: Tensor) -> Tensor:
        positions = torch.arange(ids.size(1), device=ids.device)
        x = self.tok(ids) + self.pos(positions)
        return self.head(self.norm(self.blocks(x)))


def batch(
    data: Tensor, starts: Tensor
) -> tuple[Tensor, Tensor]:
    idx = starts[:, None] + torch.arange(T + 1)
    span = data[idx]
    return span[:, :-1], span[:, 1:]


def loss_for(
    model: GPT, data: Tensor, starts: Tensor
) -> Tensor:
    x, y = batch(data, starts)
    return F.cross_entropy(model(x).flatten(0, 1), y.flatten())


def train(
    size: int, a: Tensor, b: Tensor, steps: int = 400
) -> GPT:
    if min(len(a), len(b)) <= T:
        raise ValueError("Need at least 33 IDs per split")
    torch.manual_seed(7)
    model = GPT(size)
    opt = torch.optim.AdamW(model.parameters(), lr=0.003)
    fixed = [
        torch.linspace(0, len(d) - T - 1, 32).long()
        for d in (a, b)
    ]
    for i in range(steps + 1):
        if i in (0, steps // 4, steps // 2, steps):
            model.eval()
            with torch.no_grad():
                vals = [
                    round(loss_for(model, d, s).item(), 3)
                    for d, s in zip((a, b), fixed)
                ]
            print(i, *vals)
        if i == steps:
            break
        model.train()
        starts = torch.randint(len(a) - T, (16,))
        opt.zero_grad(set_to_none=True)
        loss = loss_for(model, a, starts)
        loss.backward()
        opt.step()
    return model.eval()


@torch.no_grad()
def generate(
    model: GPT, prompt: list[int], n: int
) -> list[int]:
    rng = torch.Generator().manual_seed(19)
    ids = prompt.copy()
    for _ in range(n):
        x = torch.tensor([ids[-T:]])
        p = model(x)[0, -1].softmax(-1)
        ids.append(int(torch.multinomial(p, 1, generator=rng)))
    return ids
