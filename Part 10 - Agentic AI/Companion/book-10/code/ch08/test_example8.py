from pathlib import Path
import sys
import pytest

sys.path.insert(0, str(Path(__file__).parent))
import example8 as app

sys.path.pop(0)


def test_output(capsys: pytest.CaptureFixture[str]) -> None:
    app.main()
    assert (
        capsys.readouterr().out
        == "['evaluation needs cases.csv']\n[]\n"
    )


def test_missing() -> None:
    c = app.Claim(name="pilot", required=frozenset({"notes"}))
    assert app.gaps([c], {"video"}) == ["pilot needs notes"]
