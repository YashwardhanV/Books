import sys
from pathlib import Path
from subprocess import check_output
import pytest
from pydantic import ValidationError
from meter import Run, fake, report


def test_printed_listing() -> None:
    here = Path(__file__).resolve().parent
    result = check_output(
        [sys.executable, "meter.py"], cwd=here, text=True
    )
    assert result == (here / "expected.txt").read_text()


@pytest.mark.parametrize(
    ("key", "val"),
    [
        ("accepted", 0),
        ("hours", 0),
        ("outputs", 0),
        ("hourly", -1),
        ("hours", float("nan")),
    ],
)
def test_invalid(key: str, val: float) -> None:
    with pytest.raises(ValidationError):
        Run.model_validate(fake().model_dump() | {key: val})


def test_idle(capsys: pytest.CaptureFixture[str]) -> None:
    report(fake().model_copy(update={"hours": 8.0}))
    assert "total 400.00" in capsys.readouterr().out
