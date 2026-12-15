import subprocess
from unittest.mock import Mock

import httpx
import local
import pytest
import runner
from analyse import FakeModel, Proposal, approve


@pytest.mark.parametrize(
    "expr",
    [
        "min(minutes)",
        "sum(days)",
        "max(minutes, 9)",
        "sum(minutes) + 2",
    ],
)
def test_reject(expr: str) -> None:
    with pytest.raises(ValueError):
        approve(Proposal(expression=expr))


def test_max() -> None:
    assert approve(Proposal(expression="max(minutes)")) == "max"


def test_runner(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LAB_IMAGE", "python@sha256:" + "0" * 64)
    docker = Mock(
        return_value=subprocess.CompletedProcess(
            [], 0, stdout="54\n"
        )
    )
    monkeypatch.setattr(subprocess, "run", docker)
    assert runner.run(FakeModel().write()) == 54
    args = docker.call_args.args[0]
    for flag in (
        "--read-only",
        "--network=none",
        "--cap-drop=ALL",
        "--pids-limit=16",
    ):
        assert flag in args
    assert docker.call_args.kwargs["input"].endswith(
        "print(sum(minutes))"
    )


def test_timeout(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LAB_IMAGE", "python@sha256:" + "1" * 64)
    docker = Mock(
        side_effect=[subprocess.TimeoutExpired("run", 8), None]
    )
    monkeypatch.setattr(subprocess, "run", docker)
    with pytest.raises(subprocess.TimeoutExpired):
        runner.run(FakeModel().write())
    assert docker.call_args.args[0][:3] == ["docker", "rm", "-f"]


def test_local(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("OLLAMA_MODEL", "fake")
    message = {"content": FakeModel().write().model_dump_json()}
    reply = httpx.Response(
        200,
        request=httpx.Request("POST", "http://localhost"),
        json={"choices": [{"message": message}]},
    )
    monkeypatch.setattr(httpx, "post", Mock(return_value=reply))
    assert local.suggest() == FakeModel().write()
