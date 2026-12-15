from pathlib import Path
import sys
import pytest

sys.path.insert(0, str(Path(__file__).parent))
import example2 as app

sys.path.pop(0)


def test_output(capsys: pytest.CaptureFixture[str]) -> None:
    app.main()
    assert (
        capsys.readouterr().out
        == "R4\nrefer\n['R4'] ['read', 'refer']\n"
    )


def test_no_cross_org() -> None:
    model = app.FakeModel()
    log: list[str] = []
    user = app.Reader(org="B", groups=frozenset({"desk"}))
    pages = [app.Page(org="A", group="desk", key="private")]
    assert app.route(user, pages, model, log) == "refer"
    assert not model.seen and log == ["refer"]
