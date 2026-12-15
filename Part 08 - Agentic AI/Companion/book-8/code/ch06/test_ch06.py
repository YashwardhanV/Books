import subprocess
import sys
from pathlib import Path

import pytest
from boundary import fake_model, render


@pytest.mark.parametrize(
    "action,key,status",
    [
        ("quote", "public", "ok"),
        ("quote", "other", "denied"),
        ("send", "public", "invalid"),
        ("quote", "long", "size"),
    ],
)
def test_policy(action: str, key: str, status: str) -> None:
    rows = {"public": "<note> Label as draft.", "long": "x" * 121}
    proposed = {"action": action, "key": key}
    result, text = render(proposed, rows)
    assert result == status
    assert ("&lt;" in text) == (status == "ok")
    assert "<" not in text


def test_extra() -> None:
    p = fake_model("V2") | {"recipient": "unused"}
    assert render(p, {"V2": "x"}) == ("invalid", "")


def test_listing() -> None:
    d = Path(__file__).parent
    got = subprocess.check_output(
        [sys.executable, str(d / "boundary.py")], text=True
    )
    assert got == (d / "expected.txt").read_text()
