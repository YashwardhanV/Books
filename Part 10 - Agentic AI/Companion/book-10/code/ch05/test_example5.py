from pathlib import Path
import sys
import pytest

sys.path.insert(0, str(Path(__file__).parent))
import example5 as app

sys.path.pop(0)


def test_output(capsys: pytest.CaptureFixture[str]) -> None:
    app.main()
    assert capsys.readouterr().out == "14 days [R4]\nrefer\nrefer\n"


@pytest.mark.parametrize("choice", ["", "R4 extra", "R3"])
def test_bad_choice(choice: str) -> None:
    c = app.Evidence(key="R4", quote="14 days", active=True)
    assert app.answer([c], app.FakeModel(choice)) == "refer"
    assert (
        app.answer(
            [c.model_copy(update={"active": False})],
            app.FakeModel("R4"),
        )
        == "refer"
    )
