from pathlib import Path
import sys
import pytest

sys.path.insert(0, str(Path(__file__).parent))
import example3 as app

sys.path.pop(0)


def test_output(capsys: pytest.CaptureFixture[str]) -> None:
    app.main()
    assert (
        capsys.readouterr().out
        == "West | 14 days\nreview\nreview\n"
    )


def test_duplicate() -> None:
    c = app.Cell(row="West", column="Days", text="12", score=97)
    assert app.extract([c, c]) == "review"
    assert app.extract([]) == "review"
