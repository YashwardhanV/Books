from pathlib import Path
import sys
import pytest

sys.path.insert(0, str(Path(__file__).parent))
import example4 as app

sys.path.pop(0)


def test_output(capsys: pytest.CaptureFixture[str]) -> None:
    app.main()
    assert capsys.readouterr().out == "hold\nroll back\nstop\n"


def test_release() -> None:
    w = app.Window(
        requests=200, errors=2, forbidden_reads=0, audit_ok=True
    )
    assert app.release(w) == "continue observation"
    assert (
        app.release(w.model_copy(update={"audit_ok": False}))
        == "stop"
    )
