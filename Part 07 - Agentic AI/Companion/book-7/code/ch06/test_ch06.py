import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).parent
EXPECTED = {
    "change.py": '--- before\n+++ after\n@@ -1,4 +1,4 @@\n def label(title: str, page: int) -> str:\n     if page < 1:\n-        return title\n+        raise ValueError("page")\n     return f"{title} p.{page}"',
    "red_green.py": "before 1\nafter 0",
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
