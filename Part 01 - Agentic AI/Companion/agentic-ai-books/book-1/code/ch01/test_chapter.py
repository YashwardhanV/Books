import json
import subprocess
import sys
from pathlib import Path

import pytest

from slip import label
from stages import twice
from writers import FakeModel, plain, preview

ROOT = Path(__file__).resolve().parent


@pytest.fixture
def client() -> FakeModel:
    return FakeModel()


def run(*args: str) -> str:
    result = subprocess.run(
        [sys.executable, *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    assert result.stderr == ""
    return result.stdout


@pytest.mark.parametrize(
    ("script", "expected"),
    [
        ("draft.py", "Read: Queues\n"),
        ("slip.py", "Read: Queues\n"),
        ("reader.py", "Read: Trees\n"),
        (
            "bindings.py",
            "['Queues', 'Trees']\n['Graphs']\n['Queues', 'Trees']\n",
        ),
        ("stages.py", "function\n+\n12\n"),
        ("writers.py", "Read: Trees\nRead: A guide to Trees\n"),
    ],
)
def test_program(script: str, expected: str) -> None:
    assert run(script) == expected


def test_two_slips() -> None:
    cmd = "import draft as d; print(d.label('Trees'))"
    assert run("-c", cmd) == "Read: Queues\nRead: Trees\n"


def test_import_cache() -> None:
    assert run("-c", "import draft; import draft") == "Read: Queues\n"


def test_quiet_import() -> None:
    assert run("-c", "import slip") == ""
    assert run("-c", "import writers, reader, bindings, stages") == ""


def test_input_reaches_writer(client: FakeModel) -> None:
    assert preview("  Stacks ", client) == "Read: A guide to Stacks"
    assert preview("  Stacks ", plain) == "Read: Stacks"
    assert label(client("Stacks")) == preview("Stacks", client)


def test_repl() -> None:
    src = (
        "import slip\nshow = slip.label\n"
        "print(repr(show('  Heaps ')))\n"
        "print(show('Heaps'))\n"
        "print(show is slip.label)\n"
    )
    assert run("-c", src) == "'Read: Heaps'\nRead: Heaps\nTrue\n"


def test_steps() -> None:
    assert twice(6) == 12


def test_notebook() -> None:
    path = ROOT / "scratchpad.ipynb"
    cells = json.loads(path.read_text(encoding="utf-8"))["cells"]
    first, second, third = (cell["source"] for cell in cells)
    head, expression = first.rsplit("\n", 1)
    text = f"{head}\nprint(repr({expression}))\n{second}\n"
    assert run("-c", text + f"print({third})") == (
        "'Read: Heaps'\nRead: Heaps\nTrue\n"
    )
