from pathlib import Path
import sys
import pytest

sys.path.insert(0, str(Path(__file__).parent))
import example6 as app

sys.path.pop(0)


def test_output(capsys: pytest.CaptureFixture[str]) -> None:
    app.main()
    assert (
        capsys.readouterr().out == "25 -3000\n50 6000\n75 15000\n"
    )


def test_zero() -> None:
    m = app.Month(
        cases=0, saved_seconds=90, rupees_per_hour=600, cost=12000
    )
    assert app.net(m, 100) == -12000
    with pytest.raises(ValueError):
        app.net(m, 101)
