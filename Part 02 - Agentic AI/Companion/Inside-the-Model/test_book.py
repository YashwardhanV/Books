import importlib.util
import os
import subprocess
import sys
from pathlib import Path
from types import ModuleType

import numpy as np
import pytest
import torch

ROOT = Path(__file__).parent / "code"
torch.set_num_threads(1)


def load(n: int, name: str = "main") -> ModuleType:
    f = ROOT / f"ch{n:02}" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, f)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.mark.parametrize(
    ("n", "file", "result"),
    [
        (1, "main", "[257, 258] banana"),
        (1, "compare", "38 18"),
        (2, "main", "[0.001 0.995 0.993 0.007]"),
        (3, "trace", "30.0\n60.0"),
        (3, "main", "[0, 1, 1, 0]"),
        (4, "main", "prefix unchanged"),
        (5, "main", "parameters 61377"),
        (6, "main", "0.4055"),
        (7, "main", "0.625"),
        (7, "constraint", "may stop True"),
        (8, "main", "8192 MiB"),
        (8, "quant", "0.0059"),
        (9, "main", "fixture (4, 1, 1, 0)"),
        (10, "main", "sizes 1269 350 320"),
        (10, "curve", "64 400"),
    ],
)
def test_run(
    n: int, file: str, result: str, tmp_path: Path
) -> None:
    script = ROOT / f"ch{n:02}" / f"{file}.py"
    output = subprocess.check_output(
        [sys.executable, str(script)],
        cwd=tmp_path,
        env={
            **os.environ,
            "LOCAL_MODEL": "",
            "PYTHONUTF8": "1",
        },
        text=True,
        encoding="utf-8",
        timeout=240,
    )
    assert result in output
    if n == 10 and file == "curve":
        rows = output.splitlines()
        assert len(rows) == 6
        assert [int(row.split()[0]) for row in rows] == [
            0,
            0,
            0,
            64,
            64,
            64,
        ]
    if n == 10 and file == "main":
        assert output.count("bits/byte") == 2
        assert len(list(tmp_path.glob("tiny*.pt"))) == 2


@pytest.mark.parametrize(
    "s", ["", "a", "aaaaa", "कि🪷", "a\x00b"]
)
def test_round_trip(s: str) -> None:
    t = load(1)
    rules = t.learn(s * 3, 20)
    assert t.decode(t.encode(s, rules), rules) == s


def test_gradients() -> None:
    m = load(2)
    eps = 1e-5
    for a, grad in zip((m.w, m.b, m.v, m.c), m.gradients()):
        assert a.shape == grad.shape
        for idx in np.ndindex(a.shape):
            old = a[idx]
            a[idx] = old + eps
            plus = m.forward()[2]
            a[idx] = old - eps
            minus = m.forward()[2]
            a[idx] = old
            num = (plus - minus) / (2 * eps)
            assert abs(grad[idx] - num) < 1e-8


def test_attention() -> None:
    a = np.eye(5)
    w, y = load(4).attend(a, a, a)
    np.testing.assert_allclose(w.sum(1), 1)
    np.testing.assert_allclose(y, w)
    assert np.triu(w, 1).sum() == 0


def test_gpt() -> None:
    m = load(5, "model")
    x, y = m.batch(torch.arange(33), torch.tensor([0]))
    assert x.shape == y.shape == (1, 32)
    assert torch.equal(x + 1, y)
    net = m.GPT(40).eval()
    a = net(x)
    x[:, 16:] = 38
    b = net(x)
    torch.testing.assert_close(a[:, :16], b[:, :16])
    with pytest.raises(ValueError):
        m.train(40, y[0], x[0], 1)


def test_odds() -> None:
    f = load(6).preference
    assert f(0.4, 0.1, (0.2, 0.2)) == pytest.approx(
        f(0.1, 0.025, (0.2, 0.2))
    )


def test_distribution() -> None:
    f = load(7).distribution
    assert f([10, 10, 10], 1, 2, 0.5) == {0: 1.0}
    assert sum(f([1e4, -1e4], 1, 2, 1).values()) == 1
    with pytest.raises(ValueError):
        f([1], 0, 1, 1)


def test_cache() -> None:
    m = load(8)
    assert m.cache(32, 8, 128, 4096) == 2**29
    assert m.seconds(1000, 1) == pytest.approx(1.08)


def test_fake_client() -> None:
    m = load(9)

    def broken(_: str) -> str:
        raise TimeoutError

    assert m.score(broken) == (0, 0, 0, 6)
    assert m.score(
        lambda _: '{"topic":"memory","extra":0}'
    ) == (0, 0, 6, 0)
    assert m.demo() == (4, 1, 1, 0)


def test_uniform_bpb(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.syspath_prepend(str(ROOT / "ch10"))
    m = load(10)
    net = m.GPT(256).eval()
    for param in net.parameters():
        param.data.zero_()
    a = torch.zeros(45, dtype=torch.long)
    b = torch.zeros(71, dtype=torch.long)
    _, bpb = m.evaluate(net, a, b, len(b))
    assert bpb == pytest.approx(8.0)


def test_local_request(monkeypatch: pytest.MonkeyPatch) -> None:
    import io
    import json
    from urllib.request import Request

    m = load(9)
    monkeypatch.setenv("LOCAL_MODEL", "tiny-fixture")
    monkeypatch.setenv("LOCAL_PORT", "8080")

    def fake(req: Request, timeout: int) -> io.BytesIO:
        assert req.full_url == (
            "http://127.0.0.1:8080/v1/chat/completions"
        )
        assert timeout == 60
        assert isinstance(req.data, bytes)
        body = json.loads(req.data)
        assert body["model"] == "tiny-fixture"
        assert "TLB" in body["messages"][0]["content"]
        msg = {
            "role": "assistant",
            "content": '{"topic":"memory"}',
        }
        data = {"choices": [{"message": msg}]}
        return io.BytesIO(json.dumps(data).encode())

    monkeypatch.setattr(m, "urlopen", fake)
    assert m.local("TLB") == '{"topic":"memory"}'
