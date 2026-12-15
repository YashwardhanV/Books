from pathlib import Path

import pytest
from change import BASE, FakeModel, apply


def test_stale(tmp_path: Path) -> None:
    f = tmp_path / "label.py"
    f.write_text(BASE + "\n")
    with pytest.raises(ValueError):
        apply(f, FakeModel().propose(BASE))
    assert f.read_text() == BASE + "\n"
