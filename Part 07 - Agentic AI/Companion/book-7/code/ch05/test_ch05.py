import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).parent
EXPECTED = {
    "browser.py": "B7 | Queues",
    "routing.py": "observe again\nask for a unique edition\nopen",
}


@pytest.mark.parametrize("script", EXPECTED)
def test_example(script: str) -> None:
    proc = subprocess.run(
        [sys.executable, str(HERE / script)],
        text=True,
        capture_output=True,
        timeout=50,
    )
    assert proc.returncode == 0, proc.stderr
    assert proc.stdout.strip() == EXPECTED[script]
