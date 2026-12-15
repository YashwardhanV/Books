import re

import pytest
from contract import Reply, fake

cases = [
    ("Atlas loan?", "answer", ["a2"]),
    ("Atlas price?", "unknown", []),
]


@pytest.mark.parametrize("q,state,refs", cases)
def test_case(
    q: str, state: str, refs: list[str]
) -> None:
    r = Reply.model_validate(fake(q))
    assert r.state == state
    assert r.refs == refs
    if state == "answer":
        assert "days" in r.text.casefold()
        assert re.fullmatch(
            r"14 days\.?", r.text.casefold()
        )
    else:
        assert r.text == "No evidence."


if __name__ == "__main__":
    for case in cases:
        test_case(*case)
    print("2 cases passed")
