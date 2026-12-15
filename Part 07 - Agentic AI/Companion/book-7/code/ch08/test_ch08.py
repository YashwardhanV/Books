import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).parent
EXPECTED = {
    "turn.py": "A checkpoint records completed work. Source, notes, chapter seven.\ndiscarded\n1120 ms"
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
