from pathlib import Path
import sys
import pytest

sys.path.insert(0, str(Path(__file__).parent))
import example7 as app

sys.path.pop(0)


def test_output(capsys: pytest.CaptureFixture[str]) -> None:
    app.main()
    assert capsys.readouterr().out == "245.76 GB\n491.52 GB\n"


def test_unit() -> None:
    i = app.Index(docs=1, chunks=1, dimensions=1, copies=1)
    assert app.vector_gb(i) == 4e-9
