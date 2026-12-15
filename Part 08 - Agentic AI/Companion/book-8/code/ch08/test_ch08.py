import subprocess
import sys
from pathlib import Path

from feedback import Vote, accept, fake_model, queue


def test_review() -> None:
    db = queue()
    for _ in range(2):
        accept(db, Vote(event=3, consent=False, topic="voice"))
    assert db.execute("SELECT * FROM cases").fetchall() == [
        (3, "withheld", "pending")
    ]
    db.close()
    assert fake_model(1) != "48 h" and fake_model(2) == "48 h"


def test_listing() -> None:
    d = Path(__file__).parent
    got = subprocess.check_output(
        [sys.executable, str(d / "feedback.py")], text=True
    )
    assert got == (d / "expected.txt").read_text()
