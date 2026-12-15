from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

import torch
from bpe import encode, learn
from main import evaluate
from model import train

torch.set_num_threads(1)
s = (
    Path(__file__)
    .with_name("os.txt")
    .read_text(encoding="utf-8")
)
cut = 4 * len(s) // 5
for budget in (0, 64):
    rules = learn(s[:cut], budget)
    a = torch.tensor(encode(s[:cut], rules))
    b = torch.tensor(encode(s[cut:], rules))
    for step in (100, 200, 400):
        with redirect_stdout(StringIO()):
            net = train(256 + len(rules), a, b, step)
        n = len(s[cut:].encode())
        print(budget, step, round(evaluate(net, a, b, n)[1], 3))
