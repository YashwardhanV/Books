# 7 · Testing and code quality

## What you will build

A branch service goes offline. Your application reports that every requested book is missing. That turns a temporary outage into a false statement about the catalogue. You’ll build tests that distinguish a missing book from an unavailable service, check the HTTP request without a network and capture a useful diagnostic event. Then you’ll run the same checks before a Git commit.

## Java bridge

> JUnit discovers test methods using annotations. pytest usually discovers ordinary functions through naming conventions. A fixture gives a test the resources it declares through its parameters. A parameterized test runs the same rule against several examples.
>
> Mockito can verify calls to a collaborator. With HTTPX you can move the substitution down to the transport layer. Your real client still constructs the URL, interprets status codes and parses the body. A small local function supplies the response.

## Concepts

### A passing test is evidence about a particular claim

Consider the statement “the catalogue works.” It leaves too many questions open. A more useful claim says that a known code and a successful reply produce a trimmed title. Another says a missing code produces an explicit absence. A third says an outage stays visible as a failure.

A **test oracle** is the rule you use to decide what counts as a correct result. It might be an exact value, an exception type or a relationship between two results. An oracle that repeats the implementation can make the same mistake twice. Work from the behaviour the caller should observe.

Suppose a price report calculates an average using integer division. A test that copies the same expression may pass when the expected answer should include a fraction. A hand-calculated example with values one and two exposes the difference. Small examples make good witnesses because you can inspect them without another program.

Each useful test has a setup, an action and an observation. You may know these as arrange, act and assert. Keep the action easy to find. Several assertions can belong together when they describe the same outcome. A long sequence of unrelated operations makes the first failure hard to interpret.

A **regression test** records a behaviour that once broke. Before fixing a defect, find the smallest case that reproduces it. See the test fail for the expected reason. Then make the correction and keep the test. That sequence gives you confidence that the test can detect the original mistake.

### Choose the right distance from the implementation

A unit test checks a small piece of behaviour under your control. An integration test examines a real connection between components, such as a repository talking to PostgreSQL. An end-to-end test follows a complete path resembling a user action.

The labels are less important than the boundary. A test using a real HTTP client and a fake transport covers more than a test that replaces the entire client method. It still says nothing about real DNS, TLS, proxy settings or whether a remote service actually accepts the request.

A **stub** supplies prepared answers. A **fake** implements a small working version of a collaborator. A **spy** records interactions for later inspection. A mock can check expected interactions. One object can play several roles. The distinction helps you choose how much behaviour to reproduce.

Most tests should observe outcomes the caller depends on. If a service charges for each request, the number of calls becomes part of the behaviour. If the cost is irrelevant, checking every internal helper call can make a harmless refactor break the tests.

### Give resources a predictable lifetime

A fixture is a function pytest calls to supply something a test needs. The test asks for it by parameter name. The default scope creates a fresh fixture result for each test that uses it. Broader scopes can share expensive resources across tests in a module or session.

A generator fixture can yield a resource and resume for cleanup afterward. This connects the ownership rule in Chapter 4 with a test runner. Place cleanup beside acquisition. A fixture that fails before reaching its yield needs care because code after the yield may never run. Context managers help release earlier acquisitions.

Shared setup can quietly become shared mutable state. A test that adds a row to a session-wide dictionary may affect a later test. A reliable suite should give the same answers when you run a single case, the whole module or a different order. Use fresh state unless sharing is deliberate and observable.

### Keep diagnostics useful after the failure

A print statement can help while you watch a terminal. A long-running service needs events that a program can filter. **Structured logging** records named fields such as event, status, duration and request identifier. One JSON object per line is a common format.

Choose fields that help explain a decision. A request identifier joins several events from one operation. A stable event name lets you count failures over time. A category tells you whether a failure came from missing data, a rejected request or an unavailable dependency.

Avoid storing a reader’s full notes in a diagnostic stream. A log can survive longer than the request and travel to a different system. Even an exception message can include submitted values. Build a small list of permitted fields and test that the event stays within it.

## Build it

**Checked: 14 December 2026** · Chapter folder `ch07`

### 1 · Make one boundary explicit

Save this application module first. Running it directly demonstrates normalization without reaching a server. Its second function accepts an HTTPX client so the test can control the exchange.

**catalogue.py**

``` python
import httpx
from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
)


class Reply(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True
    )
    title: str = Field(min_length=1)


def normalize(raw: str) -> str:
    return Reply(title=raw).title


def find(
    client: httpx.Client, code: int
) -> str | None:
    response = client.get(
        f"/books/{code}"
    )
    if response.status_code == 404:
        return None
    response.raise_for_status()
    return Reply.model_validate_json(
        response.content
    ).title


if __name__ == "__main__":
    print(normalize("  Networks "))
```

**Expected output**

``` text
Networks
```

Follow the order of operations. The known absence gets a specific translation. The remaining response must pass the status check before its body is treated as a successful document. Only then does Pydantic examine the content.

An earlier design might have tried to parse every reply as a book. An HTML error page from an overloaded server could then appear as a JSON failure. That diagnosis points the developer toward parsing instead of availability. The order of two lines affects what your team learns during an incident.

There are still policy decisions. This code accepts a successful status with an invalid body only as far as the validator. A response with no content will fail model validation. If the remote contract uses a separate status for “no title,” document that outcome and test it explicitly.

### 2 · Turn examples into named cases

The files in this section start with `test_`. Run them with pytest as shown. Each test is an ordinary function. A decorator supplies several sets of parameters to the same function.

**uv run pytest -q test_titles.py**

``` python
import pytest
from pydantic import ValidationError

from catalogue import normalize


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("  Trees  ", "Trees"),
        ("A  B", "A  B"),
        ("\tGraphs\n", "Graphs"),
    ],
    ids=[
        "edges",
        "interior",
        "controls",
    ],
)
def test_clean(
    raw: str, expected: str
) -> None:
    assert normalize(raw) == expected


@pytest.mark.parametrize(
    "raw", ["", " \t"]
)
def test_blank(raw: str) -> None:
    with pytest.raises(
        ValidationError
    ) as caught:
        normalize(raw)
    assert caught.value.errors()[0][
        "loc"
    ] == ("title",)
```

**Expected output**

``` text
5 passed
```

The interior-space case protects a decision that would be easy to miss. Removing whitespace from the ends must leave deliberate internal spacing alone. A function that splits on whitespace and rejoins words with a single space would fail that case.

The second test uses a context manager. If the protected call returns normally, pytest reports the expected exception was missing. If a different exception escapes, the test fails with that exception. The location assertion checks that the intended field caused the problem.

Keep the protected block short. If you construct a bad fixture inside the same block, its validation error could satisfy the expectation before the function under test runs. A test should fail when the action it describes is removed.

Run `uv run pytest -q test_titles.py -k interior` to select the named case. Expect one passing case and four deselected cases. Useful names reduce the distance between a failure in a build log and the rule it represents.

### 3 · Put a fake behind a real client

The fixture below uses a mock transport. The handler checks the outgoing method and path before choosing a response. The request stays in process. Each test receives a fresh client and a separate lifetime for its resources.

**uv run pytest -q test_catalogue.py**

``` python
from collections.abc import Iterator

import httpx
import pytest
from pydantic import ValidationError

from catalogue import find


def respond(
    request: httpx.Request,
) -> httpx.Response:
    assert request.method == "GET"
    match request.url.path:
        case "/books/1":
            return httpx.Response(
                200,
                json={
                    "title": "  Trees "
                },
            )
        case "/books/2":
            return httpx.Response(404)
        case "/books/3":
            return httpx.Response(503)
        case "/books/4":
            return httpx.Response(
                200, json={}
            )
        case "/books/5":
            raise httpx.ReadTimeout(
                "no data",
                request=request,
            )
        case _:
            raise AssertionError(
                request.url.path
            )


@pytest.fixture
def client() -> Iterator[httpx.Client]:
    transport = httpx.MockTransport(
        respond
    )
    with httpx.Client(
        transport=transport,
        base_url="https://catalogue.test",
    ) as local:
        yield local


def test_found(
    client: httpx.Client,
) -> None:
    assert find(client, 1) == "Trees"


def test_missing(
    client: httpx.Client,
) -> None:
    assert find(client, 2) is None


def test_outage(
    client: httpx.Client,
) -> None:
    with pytest.raises(
        httpx.HTTPStatusError
    ) as caught:
        find(client, 3)
    assert (
        caught.value.response.status_code
        == 503
    )


def test_malformed(
    client: httpx.Client,
) -> None:
    with pytest.raises(ValidationError):
        find(client, 4)


def test_timeout(
    client: httpx.Client,
) -> None:
    with pytest.raises(
        httpx.ReadTimeout
    ):
        find(client, 5)
```

**Expected output**

``` text
5 passed
```

The `match` statement compares a value with successive patterns. These cases use literal strings. The final underscore accepts any remaining value and makes an unexpected request fail loudly. A default reply of 404 would conceal a typo in the requested path.

The five tests separate five states. A found book produces content. An unknown identifier produces absence. A server outage supplies a real HTTP response representing failure. A malformed successful reply violates the data contract. A read timeout interrupts the exchange before a usable response arrives.

Notice what the timeout test establishes. It forces the client to receive a specific exception and verifies that your function preserves it. It never measures a clock. A test that sleeps for a real timeout would be slower and more sensitive to machine load.

A subtle issue appears if you put the fixture into one test module and expect every sibling module to discover it. Put deliberately shared fixtures in `conftest.py` at the relevant directory level. Keep local fixtures close to their tests until sharing provides a clear benefit.

### 4 · Use coverage to locate an unanswered question

Run the following command from this chapter’s folder. The coverage plugin observes which statements and branches execute during the tests.

`uv run pytest -q --cov=catalogue --cov-branch --cov-report=term-missing`

**Expected result** · Ten tests pass at this point. With the event test from step five, eleven pass. The report names `catalogue.py` and marks the direct-run demonstration as missed when pytest imports the module. Line numbers depend on formatting.

**Statement coverage** asks whether execution reached a line. **Branch coverage** asks which possible exits from a decision ran. The 404 condition has two paths. A suite that retrieves only existing books can execute the condition many times while never taking the missing-book branch.

Coverage cannot tell you whether an assertion would notice a wrong result. Imagine replacing the return for a missing book with an empty string. A test that merely calls the function still covers the line. The identity assertion in `test_missing` would detect the change.

A useful review technique is to imagine a plausible incorrect implementation. Would any test turn red? Substituting `return None` for the status check would conceal the outage. The outage test protects that decision. Replacing `strip` with a whitespace collapse would affect a different test. Each test pays for a particular piece of confidence.

You can add a coverage threshold once you understand the baseline. Start with the branches that protect readers from losing work or receiving a false result. An arbitrary percentage can encourage tests that execute code without establishing anything useful.

### 5 · Record an event you can query

This logger writes one JSON object to standard output. The formatter uses only selected fields. The application supplies the event name and the extra values separately. The handler belongs to the entry point so importing the module leaves other loggers alone.

**events.py**

``` python
import json
import logging
import sys


class JsonLine(logging.Formatter):
    def format(
        self, record: logging.LogRecord
    ) -> str:
        return json.dumps(
            {
                "event": record.getMessage(),
                "level": record.levelname,
                "request_id": getattr(
                    record, "rid", None
                ),
                "status": getattr(
                    record,
                    "status",
                    None,
                ),
            },
            separators=(",", ":"),
        )


def main() -> None:
    log = logging.getLogger(
        "reading.room"
    )
    log.setLevel(logging.INFO)
    log.propagate = False
    handler = logging.StreamHandler(
        sys.stdout
    )
    handler.setFormatter(JsonLine())
    log.addHandler(handler)
    try:
        log.info(
            "lookup.done",
            extra={
                "rid": "r7",
                "status": 404,
            },
        )
    finally:
        log.removeHandler(handler)
        handler.close()


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
{"event":"lookup.done","level":"INFO","request_id":"r7","status":404}
```

The logger creates a record. The handler chooses a destination. The formatter decides what bytes of text the reader should see after encoding. Separating these decisions lets the same application emit human-readable output locally and structured output in a service.

The event name stays stable even when the request identifier changes. A query can count all lookups, then group by status. Keeping status numeric makes numeric filters straightforward. The request identifier is an example label rather than a reader’s name.

The message itself is included, so the application still needs discipline. Passing a complete document as the message would bypass your careful selection of extra fields. Reserve the message for a controlled event name and place approved data in separate attributes.

The next test captures the actual emitted line. It parses JSON before making assertions so harmless whitespace changes cannot break the contract.

**uv run pytest -q test_events.py**

``` python
import json

import pytest

from events import main


def test_event(
    capsys: pytest.CaptureFixture[str],
) -> None:
    main()
    out = capsys.readouterr().out
    event = json.loads(out)
    assert event == {
        "event": "lookup.done",
        "level": "INFO",
        "request_id": "r7",
        "status": 404,
    }
```

**Expected output**

``` text
1 passed
```

The fixture `capsys` captures writes to standard output and standard error. Another fixture, `caplog`, is useful when you want to examine logging records before formatting. The question here concerns the actual serialized line, so output capture is appropriate.

### 6 · Put a fast check before a commit

A Git hook is a program Git invokes at a defined point in its workflow. A pre-commit hook can stop a commit when a check fails. The pre-commit tool manages these hooks using a configuration file. Install them only in a practice repository you control.

For this section, use a separate Git repository containing the Chapter 7 files and the project configuration from the opening pages. Save the following configuration as `.pre-commit-config.yaml` in its root. Each local hook delegates to the tools pinned in your uv project.

``` yaml
repos:
  - repo: local
    hooks:
      - id: lint
        name: Ruff
        entry: uv run ruff check .
        language: system
        pass_filenames: false
      - id: types
        name: Strict types
        entry: uv run mypy --strict .
        language: system
        pass_filenames: false
      - id: tests
        name: Fast tests
        entry: uv run pytest -q
        language: system
        pass_filenames: false
```

**Expected result** · Saving the configuration alone changes no commits. In the practice repository, stage the configuration and chapter files. Run `uv run pre-commit install` to install the hook, then `uv run pre-commit run --all-files`. Expect three passing checks when the project is set up correctly.

Setting `pass_filenames` to false keeps the commands responsible for choosing their targets. This example checks the small project as a unit. On a large codebase you may restrict linting to changed files while keeping type checks broad enough to include callers.

A local hook gives quick feedback. A shared continuous integration service can run the same checks in a clean environment after changes are pushed. Keep long integration jobs separate when they make local feedback too slow. Check the actual commands into source control so both environments agree about success.

### Reading a failure report · A test that passed for the wrong reason

A developer reports that a new test catches duplicate book identifiers. The setup constructs two requests with the same identifier. The second request also has a blank title. Its response is an error, so the test passes. The developer removes the uniqueness check during a refactor. The test stays green.

Tracing the request reveals that validation rejected the blank title before storage ran. The test never reached the rule named in its title. Changing the second title to valid text exposes the missing uniqueness check. Checking a specific conflict status and the final stored record makes the observation stronger.

Now imagine that the test always chooses identifier one. It passes when run first and fails after another test adds a record. The data setup has become a hidden dependency. A fresh fixture or an isolated transaction can restore a known starting state. Random identifiers may reduce collisions but leave the shared-state problem in place.

One useful discipline is to make each negative example resemble a successful example except for the feature under examination. A blank title test supplies a valid identifier. A duplicate identifier test supplies a valid title. A malformed body test reaches the intended parsing boundary with a recognized route and method.

Some problems require several conditions to interact. A lost update needs two callers operating on the same old version. A timeout during commit depends on the order of events. For these cases, make the sequence explicit. Use signals to place the participants in the intended states before allowing the next operation.

A reliable concurrency test might pause both writers just after they read the original version. It can then allow one writer to finish before releasing the other. The expected observation concerns the final stored version and the second writer’s outcome. A fixed sleep would merely increase the chance of one schedule.

When the failure is intermittent, record the smallest input, environment and ordering information that reproduce it. A failing test with a clear diagnostic becomes a useful part of future design discussions. A collection of retries that occasionally passes leaves the underlying guarantee uncertain.

The final quality check is whether a new teammate can understand the consequence of failure. A name such as `test_failed_replace_preserves_original` tells the reader which promise broke. A name referring only to a ticket number sends them outside the code before they can even start investigating.

A failure report should also show the actual observation. Capturing the status and a small safe error category is often enough. Avoid an assertion message that includes an entire request when the same suite may eventually run against realistic private documents. Test diagnostics deserve the same care as application logs.

## What goes wrong

### A test passes alone and fails in the suite

**Clue.** Reversing execution order changes the answer. **Cause.** A fixture, environment variable or global cache survived beyond its intended scope. **Repair.** Give the test fresh data and use a fixture that restores any state it changes.

### A broken URL looks like a normal miss

**Clue.** Every lookup returns absence even for a known book. **Cause.** A permissive fake returns 404 for all unfamiliar paths. **Repair.** Reject unexpected paths explicitly. Include a known successful request alongside the missing case.

### Coverage rises while a defect survives

**Clue.** The affected line is marked covered. **Cause.** Execution reached it but no assertion distinguished the wrong result. **Repair.** Find a concrete counterexample and assert the observable outcome.

### Each event appears twice

**Clue.** Two identical lines share a request identifier. **Cause.** Multiple handlers received the same record, often through propagation to a parent logger. **Repair.** Give one layer responsibility for handler setup and check the logging hierarchy.

## Interview corner

### 1 · How do fixtures help isolation?

They give setup and cleanup an explicit lifetime. The default function scope lets each test start with a fresh resource even when many tests use the same setup code.

### 2 · Why mock the transport?

A controlled transport preserves request construction and response handling. It can reproduce outages deterministically while avoiding network dependencies. Real connectivity still belongs in a separate check.

### 3 · How would you evaluate a high-coverage suite?

Look for missing decisions, weak assertions and failures the suite cannot detect. Check whether a realistic change to a critical condition causes a meaningful failure.

## Shelf step

Write the expected outcomes for three lookups. An existing book returns its chapters. A missing book returns a defined absence. An unavailable database produces a service failure. A reader should never be told their book disappeared because a connection failed.

Choose a short event vocabulary for imports. Record an operation identifier, a final outcome and a section count after successful completion. A failed import should never emit an event claiming the book was stored. Keep raw chapter contents out of the event.

## Recap

- Give each test an observable claim and a trustworthy expected result.
- Control the boundary closest to the behaviour you want to examine.
- Use fixture scopes to prevent accidental state sharing.
- Let coverage reveal unvisited paths and assertions protect meaning.
- Keep logs structured and quality checks easy to repeat.

## Workbook pointer

Exercises: Workbook 1, Chapter 7.
