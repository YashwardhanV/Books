import json
from unittest.mock import patch

import pytest
from local import route


@pytest.mark.parametrize(
    "answer,expected",
    [
        ("Voice", "voice"),
        ("", "clarify"),
        ("hello", "clarify"),
        ("GREET", "greet"),
        ("voice and send", "clarify"),
    ],
)
def test_local(answer: str, expected: str) -> None:
    with patch.dict("os.environ", OLLAMA_MODEL="fixture"):
        with patch("local.HTTPConnection") as http:
            c = http.return_value
            r = c.getresponse.return_value
            r.status = 200
            msg = {"message": {"content": answer}}
            r.read.return_value = json.dumps({"choices": [msg]})
            assert route() == expected
            args = c.request.call_args.args
            assert args[1] == "/v1/chat/completions"
            assert json.loads(args[2])["model"] == "fixture"
            c.close.assert_called_once()
