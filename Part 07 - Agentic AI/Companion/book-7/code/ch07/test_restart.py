import sqlite3
import subprocess
import sys
from pathlib import Path

INTERRUPT = """import os
import sys
from checkpoint import process
from pathlib import Path

try:
    process(Path(sys.argv[1]), 'job', crash=True)
except InterruptedError:
    os._exit(17)
"""
RESUME = """import sys
from checkpoint import process
from pathlib import Path

print(process(Path(sys.argv[1]), 'job'))
"""


def test_different_interpreters(tmp_path: Path) -> None:
    db = tmp_path / "persistent.db"
    root = Path(__file__).parent
    first = subprocess.run(
        [sys.executable, "-c", INTERRUPT, str(db)],
        cwd=root,
        timeout=5,
    )
    assert first.returncode == 17
    con = sqlite3.connect(db)
    try:
        assert con.execute("SELECT * FROM notes").fetchall() == [
            ("job", 0, "note-A")
        ]
    finally:
        con.close()
    for _ in range(2):
        done = subprocess.run(
            [sys.executable, "-c", RESUME, str(db)],
            cwd=root,
            timeout=5,
            check=True,
            capture_output=True,
            text=True,
        )
        assert (
            done.stdout.strip() == "['note-A', 'note-B', 'note-C']"
        )
