from pathlib import Path
import sys
import pytest

sys.path.insert(0, str(Path(__file__).parent))
import example1 as app

sys.path.pop(0)


def test_output(capsys: pytest.CaptureFixture[str]) -> None:
    app.main()
    assert capsys.readouterr().out == "2/4 verified in time\n"


def test_empty() -> None:
    with pytest.raises(ValueError):
        app.report([])
