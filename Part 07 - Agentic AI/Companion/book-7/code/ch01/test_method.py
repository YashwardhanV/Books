import pytest
from handshake import Plan, dispatch
from pydantic import ValidationError


def test_resources() -> None:
    plan = Plan(method="resources/list")
    assert (
        dispatch(
            ["initialize", "result", "initialized"],
            {"resources"},
            plan,
        )
        == "resources/list"
    )


def test_unknown_operation() -> None:
    with pytest.raises(ValidationError):
        Plan.model_validate({"method": "unknown"})
