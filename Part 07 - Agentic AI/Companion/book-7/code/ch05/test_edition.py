import browser
import pytest
from playwright.sync_api import Error


def test_wrong_edition(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        browser, "PAGE", browser.PAGE.replace("B7 |", "B8 |")
    )
    with pytest.raises(AssertionError, match="B7"):
        browser.lookup(browser.FakeModel().decide())


def test_ambiguous_button(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        browser, "PAGE", browser.PAGE + "<button>Search</button>"
    )
    with pytest.raises(Error, match="strict mode violation"):
        browser.lookup(browser.FakeModel().decide())
