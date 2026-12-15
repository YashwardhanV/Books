import os
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from change import BASE, FakeModel, apply

TEST = """import pytest
from label import label

def test_existing() -> None:
    assert label("AI", 1) == "AI p.1"

@pytest.mark.parametrize("p", [0, -1])
def test_invalid(p: int) -> None:
    with pytest.raises(ValueError, match="page"):
        label("AI", p)
"""


def check(root: Path) -> int:
    proc = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "test_label.py"],
        cwd=root,
        capture_output=True,
        text=True,
        timeout=20,
        env={**os.environ, "PYTEST_DISABLE_PLUGIN_AUTOLOAD": "1"},
    )
    if proc.returncode not in (0, 1):
        raise RuntimeError(proc.stdout + proc.stderr)
    if proc.returncode and "2 failed, 1 passed" not in proc.stdout:
        raise RuntimeError(proc.stdout)
    return proc.returncode


with TemporaryDirectory() as folder:
    root = Path(folder)
    file = root / "label.py"
    file.write_text(BASE)
    (root / "test_label.py").write_text(TEST)
    print("before", check(root))
    apply(file, FakeModel().propose(file.read_text()))
    print("after", check(root))
