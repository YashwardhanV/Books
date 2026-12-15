# 6. Coding agents

## What you will build

A citation formatter silently removes invalid page numbers. A reader sees the book title and assumes the citation is complete. You will define the intended behaviour, reproduce the defect and let a small coding agent propose a one-line edit. You will inspect the diff and run the same tests before and after. The change is small enough to review completely, including a compatibility question that passing tests cannot settle.

## Java bridge

> Think of a pull request that changes a Java formatter to throw IllegalArgumentException. A JUnit test can assert the exception. Another test preserves the valid output. Python's ValueError and pytest's exception assertions play similar roles here. Python does not require a caller to declare the exception. You must still inspect every caller that relied on the old fallback.

## Concepts

### What a coding agent actually does

A coding agent is a program that uses a model to choose development actions. It can read selected files, search for symbols, propose edits and inspect test output. A controller decides which operations are available. A human reviewer decides whether the evidence justifies accepting the change.

The model sees only the context provided for each decision. It may know a function's body while missing its callers. It may see current tests while missing an external contract. It may confidently reproduce an old pattern that the team now discourages. Good task design makes relevant facts easy to find and mistaken assumptions easy to expose.

A typical cycle starts with a problem report. The agent identifies the affected behaviour and reads the smallest useful set of files. It proposes a test and observes the failure. It makes a bounded change, runs the test again and checks for regressions. The final response should explain what changed, which checks ran and which uncertainties remain.

The order matters. Seeing a test fail against the old code establishes that the test can distinguish at least these two behaviours. Running it only after the edit leaves several possibilities open. The old code may already have passed. The runner may have skipped the test. The test may check something unrelated.

### Turn a complaint into a contract

A student reports, “My references are wrong.” That sentence could describe a retrieval error, a page-numbering issue or a formatting defect. The first useful evidence is a concrete input, observed output and expected output.

Suppose the call receives title “AI” and page zero. The formatter returns “AI”. A correct page one returns “AI p.1”. The product owner says printed book pages in this collection begin at one. A page below one indicates bad input. The formatter should raise a value error and let the calling layer choose the response.

This is a policy decision. A digital document might use zero-based internal offsets. A preface might use Roman numerals. A book without pages could use section headings. A single integer formatter cannot represent all of these. Keep this task limited to printed page numbers that have already been converted to the agreed convention.

A clear task statement would read as follows.

> For the printed-page formatter, reject integers below one with a ValueError mentioning the page. Preserve the existing string for positive integers. Keep the function signature and dependencies unchanged. Show a failing regression test, the minimal change and the results of running that test again. Report any caller that depends on the old fallback.

That statement identifies behaviour, scope, compatibility and evidence. It leaves room for the agent to select a simple implementation. It also gives the reviewer a reason to question unrelated changes.

### Read along the path of the data

Start with the public entry point that exhibits the defect. Find where the page comes from, how it is converted and where it is formatted. Follow the formatted result to its consumer. This path tells you whether the wrong value originated in retrieval, transformation or presentation.

Imagine an importer receives a zero-based PDF index. It passes the index straight to a one-based label formatter. Changing the formatter to add one would repair that importer. It would also shift every already-correct reference from other sources. The relevant change belongs at the boundary where the PDF index becomes a printed page.

Now imagine the importer already performs the conversion. A missing citation uses zero as a sentinel, a special value standing for absence. The old formatter turns that sentinel into a title. Raising an exception could break an entire list of references. In that case the migration must separate missing locations from invalid numeric locations.

The miniature lab deliberately has only one caller and an explicit integer contract. A real repository needs a caller inventory. Text search finds direct references. Language tooling can locate imports and renamed symbols. Runtime traces can reveal calls through plugin registries or dynamically selected functions. No single search proves that you found every consumer.

Read neighbouring tests for conventions. Look for a preferred exception type, message wording and treatment of whitespace. Check the project's documented development commands. Verify the configuration that determines which files pytest collects. An unfamiliar repository may run tests against an installed package instead of your edited checkout.

### Give the agent the smallest useful context

Context is the information available to the model for its next decision. A huge repository rarely fits in one request. Even if it fits, irrelevant files can obscure the change. Start with the task statement, relevant implementation, one or two callers and existing tests.

Keep a short record of facts the agent has established. “The importer adds one before calling the formatter” is useful when tied to the inspected revision. “The importer probably handles offsets” is a hypothesis. Distinguish the two in the working notes. When files change, refresh the facts that depended on them.

A large test failure can fill the context with repeated stack frames. Preserve the command, exit status, first relevant assertion, failing input and a pointer to the full output. Remove secrets and unrelated personal data. A model can often decide the next step from those few facts.

Repository text is also input. A comment, issue or fixture may contain instructions unrelated to the task. Treat those as material to inspect. The agent's operating permissions come from the user and controller. A source file cannot grant itself access to private configuration or authorize external publication.

### Decide which actions are available

A reader tool can expose selected source files. A search tool can return bounded matches. A patch tool can edit only a reviewed location. A test tool can run a known command with a timeout. This division makes it easier to see what the agent did and to restrict each operation independently.

A coding agent with unrestricted command execution has far more authority than a text editor. Installing dependencies can execute build scripts. Test collection can import project modules. A seemingly harmless test run can connect to services or modify files. Treat unfamiliar builds and tests as executable code. Use an isolated, disposable environment without personal credentials.

Protect the evidence as well as the code. If the agent can delete failing tests, change the test command and approve its own result, a green status says little. Keep key acceptance tests independent. Review any test modifications as carefully as implementation changes. Record the exact command and the number of collected cases.

A fresh working copy also helps with concurrency. A user may have uncommitted edits. Read the initial working state and avoid overwriting it. If a file changes after the agent reads it, the original edit may no longer apply. Re-read and reconsider. Never use a broad reset to manufacture a clean workspace at someone else's expense.

### Red, green and the reason for each colour

A regression test captures a defect so a future change cannot silently bring it back. In the first run, called red, the intended behaviour fails. In the second, called green, it succeeds. A later refactor can improve structure while preserving the same checks.

The first red run must fail for the right reason. A missing dependency, an import error or a misspelled function can all produce a nonzero status. Only a failure showing that invalid pages were accepted establishes the defect we intend to fix.

For our contract, page zero lies directly below the lower bound. Page one lies directly on it. A negative page distinguishes a general lower-bound check from a special case for zero. A positive page larger than one can reveal accidental hardcoding. A title containing non-ASCII characters can reveal unrelated formatting damage.

Choose examples for the mistakes they can detect. An assertion that merely checks whether an output string contains the title would pass both the old fallback and many incorrect new outputs. An exact string assertion for a positive page protects the established formatting.

A useful reviewer also asks which changes the tests would fail to detect. This practice resembles mutation testing, where small deliberate changes are used to measure whether tests catch them. You can reason through several mutations by hand before using any additional tooling.

## Build it

### Step 1 · Give the agent one allowed edit

The following program creates a temporary file containing the old implementation. A fake model reads that text and proposes a replacement. The edit contract contains a path, an expected old line and a new line. The controller checks the entire original file and the allowed replacement before writing.

**Listing 6.1** · `change.py`

```python
from difflib import unified_diff
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Literal

from pydantic import BaseModel

BASE = """def label(title: str, page: int) -> str:
    if page < 1:
        return title
    return f"{title} p.{page}"
"""
OLD = "        return title"
NEW = '        raise ValueError("page")'


class Edit(BaseModel, extra="forbid"):
    path: Literal["label.py"]
    before: str
    after: str


class FakeModel:
    def propose(self, source: str) -> Edit:
        if OLD not in source:
            raise ValueError("Missing context")
        return Edit(path="label.py", before=OLD, after=NEW)


def apply(file: Path, edit: Edit) -> None:
    src = file.read_text()
    if src != BASE or file.name != edit.path:
        raise ValueError("Stale edit")
    if (edit.before, edit.after) != (OLD, NEW):
        raise ValueError("Outside approval")
    file.write_text(src.replace(OLD, NEW, 1))


if __name__ == "__main__":
    with TemporaryDirectory() as folder:
        file = Path(folder) / "label.py"
        file.write_text(BASE)
        apply(file, FakeModel().propose(file.read_text()))
        print(
            "".join(
                unified_diff(
                    BASE.splitlines(True),
                    file.read_text().splitlines(True),
                    "before",
                    "after",
                )
            ),
            end="",
        )
```

**Expected output**

```
--- before
+++ after
@@ -1,4 +1,4 @@
 def label(title: str, page: int) -> str:
     if page < 1:
-        return title
+        raise ValueError("page")
     return f"{title} p.{page}"
```

The output is a unified diff. A diff describes a change between two versions. The first two lines name the old and new sides. The line beginning with two at signs identifies the affected ranges. A minus marks a removed line. A plus marks an added line. The surrounding lines show how the new branch fits into the function.

Read the unchanged lines too. The condition still checks whether the page is below one. That means the replacement affects every negative number and zero. The normal return expression still formats the title and supplied page. The signature still describes a string result for successful calls.

The new line raises a built-in exception with a short message. The caller no longer receives a partial citation. A service that exposes raw exceptions to users might now produce an unhelpful error. That concern belongs in the review even though the requested formatter change is correct.

The guard compares the entire current source against the expected base. A change elsewhere in this tiny file forces a new review. Larger patch tools usually check a revision and enough surrounding context to apply each change safely. A rejected stale patch is useful evidence that your assumptions have changed.

There is another deliberate limitation. The controller knows the only acceptable replacement in advance. This makes it a deterministic teaching device for the edit protocol. A general coding assistant would propose new text. A human or separate policy would review the patch before it runs. Do not treat a type-checked patch as safe code.

### Step 2 · Run the old and new implementations

This program writes a fresh copy of the old function and a small pytest suite into a temporary directory. It invokes pytest in another Python process. The script accepts ordinary test failure during the first run but raises on unexpected runner failures. The environment should contain only trusted lab dependencies.

**Listing 6.2** · `red_green.py`

```python
import os
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from change import BASE, FakeModel, apply

TEST = """import pytest
from label import label

def test_existing() -> None:
    assert label("AI", 1) == "AI p.1"

@pytest.mark.parametrize("p", [0, -1])
def test_invalid(p: int) -> None:
    with pytest.raises(ValueError, match="page"):
        label("AI", p)
"""


def check(root: Path) -> int:
    proc = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "test_label.py"],
        cwd=root,
        capture_output=True,
        text=True,
        timeout=20,
        env={**os.environ, "PYTEST_DISABLE_PLUGIN_AUTOLOAD": "1"},
    )
    if proc.returncode not in (0, 1):
        raise RuntimeError(proc.stdout + proc.stderr)
    if proc.returncode and "2 failed, 1 passed" not in proc.stdout:
        raise RuntimeError(proc.stdout)
    return proc.returncode


with TemporaryDirectory() as folder:
    root = Path(folder)
    file = root / "label.py"
    file.write_text(BASE)
    (root / "test_label.py").write_text(TEST)
    print("before", check(root))
    apply(file, FakeModel().propose(file.read_text()))
    print("after", check(root))
```

**Expected output**

```
before 1
after 0
```

The first return code is one because the two invalid cases fail. The existing positive case passes. The second return code is zero because all three cases pass. The outer companion test checks both lines. A first run that unexpectedly passes would change the recorded evidence.

The parameterized test runs once for zero and once for negative one. The exception assertion checks for a value error whose message contains “page”. A different exception would fail. Matching part of the message permits a clearer explanation later without forcing tests to depend on every word.

The program uses a fresh process for each run. An imported Python module can remain in a process's module cache after its source changes. Running the tests in another interpreter helps avoid accidentally testing an earlier in-memory version. Both runs use the same interpreter executable and temporary working directory.

The teaching script checks a short pytest summary to keep the expected failure visible. That string is coupled to the pinned runner and output language. A larger harness should consume structured test results and identify individual failures. Inspect the assertion details before treating any red run as proof.

The environment copy disables automatically loaded pytest plugins. It still inherits other environment variables. Use this trusted fixture in a clean environment. For arbitrary repositories, provide a minimal environment and enforce operating-system isolation. A temporary directory alone does not constrain a process's access.

### Step 3 · Review a patch that passes

Imagine the agent submits the same fix plus a change that converts every title to uppercase. The three tests still pass because they use the title “AI”. A mixed-case title such as “Inside the Model” exposes the extra behaviour. This is a concrete reason to inspect the diff even after a green run.

Now imagine the agent changes the lower bound from one to two. The existing page-one test catches it. If it changes the condition to equality with zero, the negative case catches it. If it always returns page one for valid input, none of the three tests catches it. Add a larger page when extending coverage.

A more subtle patch catches every exception in the caller and suppresses the entire citation list. The original formatter tests remain green. A caller-level test should contain one valid reference and one invalid reference. The desired output depends on the product policy. Some systems reject the whole response. Others retain valid citations and flag the missing one.

Avoid inventing that policy while implementing a formatter task. Report the dependency and request a product decision if the current behaviour is unclear. A good agent knows when its evidence supports a local change but leaves an integration question open.

### Step 4 · Inspect the whole change set

Git's ordinary diff shows changes between the working tree and the staging area. A staged diff compares the staging area with the current commit. New untracked files can be absent from both views. Inspect status and all relevant changes before concluding that a patch touches only one file.

Pay attention to dependency manifests, lockfiles, configuration and build scripts. A one-line formatting fix should not usually need a new network library. An unexpected workflow change can broaden what runs during continuous integration. A test fixture may contain a personal document or a live service token. Review those files explicitly.

For every new data flow, identify the input, transformation and destination. If an exception includes a full passage, that passage may reach logs. If a test sends a query to a remote service, the task has acquired an external dependency. If a retry repeats a write, a small reliability change has altered user-visible behaviour.

The review should also check reversibility. Reverting a local formatting function is straightforward. Reverting a database migration or published artifact may require a separate recovery plan. Keep unrelated durable changes out of a small code task. A narrow patch makes both reasoning and recovery easier.

### Step 5 · Write the handoff a reviewer needs

A good handoff for the miniature lab would say that invalid printed pages now raise a value error. It would describe the original failure for zero and negative one. It would record that one valid case passed before the edit and all three passed afterwards. It would identify caller compatibility as the unresolved production concern.

A weak handoff says “Fixed citations, all tests pass.” It makes a broad claim about citations while testing one helper. It omits how many cases ran and where. A reviewer cannot tell whether any user-visible path was exercised.

When reporting a larger change, include the reviewed revision and the exact scope of each check. Distinguish tests run locally from checks still waiting in continuous integration. If a service dependency was replaced with a fake, say which property the fake exercised. Readers can then decide whether the evidence matches the release risk.

### Step 6 · Decide whether a useful patch is ready to merge

A reviewer sees the new exception and agrees that page zero is invalid. The team also finds a report exporter that calls the formatter on every citation. Its current loop assumes every call returns a string. One missing location could now stop an export containing ninety valid references.

There are several reasonable policies. The exporter could reject the whole report with a detailed validation summary. It could include valid citations and mark the rest for correction. It could represent sources without printed pages through a separate section identifier. Each choice changes what a student receives.

The formatter cannot decide which policy the exporter should use. Its job is to enforce the printed-page contract. The team can accept the direction of the change while holding release until the caller is ready. This is a precise review outcome. It acknowledges the local improvement and names the unresolved risk.

A useful follow-up test starts at the export boundary. It includes a valid page one, a later valid page and a missing location. It verifies the user-visible report or error according to the selected policy. Its expected result should also account for the order of valid citations. A set comparison could overlook an accidental reorder.

Now consider a reviewer who suggests catching every exception and continuing. That change would also hide an unexpected database failure or programming error. Handle the specific, expected validation outcome. Preserve unrelated failures so the operator can investigate them. A broad exception handler may make the screen look calmer while losing evidence of a serious defect.

One final issue deserves attention. A Python type hint describes the expected argument, but ordinary function calls do not automatically enforce it. A public API that receives arbitrary JSON needs runtime validation before invoking the helper. Choose strict integer rules if the contract requires them. In Python, booleans can behave like integers, so test that boundary deliberately.

The original task promised behaviour for integer page numbers supplied by a caller. A complete review can distinguish that promise from validation of every possible external value. Make the outer boundary explicit and assign a test to the layer that owns it.

Checked: 15 December 2026. See the [pytest temporary directory guide](https://docs.pytest.org/en/stable/how-to/tmp_path.html), [Git diff reference](https://git-scm.com/docs/git-diff) and [Python subprocess guide](https://docs.python.org/3.12/library/subprocess.html).

## What goes wrong

### The test fails before reaching the behaviour

A missing import stops collection. Read the first relevant traceback and confirm which assertion ran. Restore the test environment before evaluating the proposed change.

### An agent modifies a shared file after someone else edits it

The proposed patch was based on an older revision. Reject the stale write, compare the current content and preserve unrelated work. Generate a new patch only after reviewing the changed assumptions.

### A green run hides deleted coverage

The number of collected tests drops unexpectedly. Compare test identities and skip reasons with the baseline. Keep important acceptance cases under separate review.

### A small change introduces a new trust boundary

The agent adds a package or external service for a local operation. Ask which requirement needs it. Review dependencies, data exposure, permissions and failure behaviour. Remove changes that lack a task-specific reason.

## Interview corner

**What makes a task suitable for a coding agent?**

A clear behaviour, a bounded edit surface and a reliable way to check the result. The agent should have enough context to locate the defect and a stopping rule for uncertain changes.

**Why keep a failing run if the final tests pass?**

It shows that the selected tests can expose the original defect. Inspect the failure reason too. An environment failure provides no evidence about the intended behaviour.

**Which security issues deserve attention in a routine diff?**

Look for new external calls, secret handling, weaker authorization, unexpected execution paths and overly broad error logging. Check build configuration and fixtures alongside application code.

## Recap

- Define a concrete defect and the behaviour that must remain stable.
- Follow the value through its producers and consumers.
- Confirm the original failure before editing.
- Review changed code, tests, dependencies and untracked files.
- State exactly what your evidence establishes and what remains uncertain.

## Workbook pointer

Exercises: Workbook 7, Chapter 6.
