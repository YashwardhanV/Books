import pytest

from ch08.modes import Mode, policy


@pytest.mark.parametrize(
    "mode,expected",
    [
        ("ask", ["pause", "pause", "pause", "deny"]),
        ("allow-list", ["run", "pause", "pause", "deny"]),
        ("auto", ["run", "run", "pause", "deny"]),
    ],
)
def test_table(mode: Mode, expected: list[str]) -> None:
    menu = {"find", "open", "export"}
    calls = ["find", "open", "export", "remove"]
    results = [policy(mode, key, menu, {"find"}) for key in calls]
    assert results == expected


def test_revoke() -> None:
    assert policy("auto", "export", set(), {"export"}) == "deny"
    assert policy("auto", "other", {"other"}, {"other"}) == "deny"
