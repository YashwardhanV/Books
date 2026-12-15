import os
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).parent
EXPECTED = {
    "checkpoint.py": "after commit\n['note-A', 'note-B', 'note-C']\n['note-A', 'note-B', 'note-C']",
    "queue_lab.py": "pending 1\n['note-A', 'note-B', 'note-C']\nack 1",
}


@pytest.mark.parametrize("script", EXPECTED)
def test_example(script: str) -> None:
    if script == "queue_lab.py" and os.getenv("TEST_REDIS") != "1":
        pytest.skip("requires a dedicated test Redis")
    proc = subprocess.run(
        [sys.executable, str(HERE / script)],
        text=True,
        capture_output=True,
        timeout=50,
    )
    assert proc.returncode == 0, proc.stderr
    assert proc.stdout.strip() == EXPECTED[script]
