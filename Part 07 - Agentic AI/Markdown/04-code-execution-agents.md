# 4. Code-execution agents

## What you will build

Your reading tracker includes a column of minutes. You want an agent to write a Python calculation and report a trustworthy total. You will let it propose a tiny expression, inspect the expression, rebuild a known program and prepare an isolated run. The design keeps private rows away from the model. It also shows why a program that finishes successfully can still give you the wrong answer.

## Java bridge

> Imagine receiving a string that describes a report in a Java web service. You could map a small set of recognised requests to methods on a report class. Executing arbitrary compiled classes would require a much stronger boundary. Here you will inspect a Python expression as structured data. Only two shapes are accepted. A separate process runs a program rendered from those choices.

## Concepts

### What exactly are you allowing?

“The agent can run Python” leaves several important questions unanswered. Who chooses the program? Which files can it see? Can it start other processes? How long can it run? Where can it send results? What happens when the user cancels? Each answer changes the amount of authority you are handing over.

Start with a narrower question. Your student wants the sum of four reading sessions. The column contains 12, 18, 0 and 24. No external information is necessary. No package installation is necessary. The program needs four integers and permission to emit one integer. A design that shares an entire home directory already gives away much more than the task requires.

For this example a direct Python function is the simplest production solution. We use generated code because you need to learn where the boundaries belong. As a system grows, you can move from predefined reports to restricted expressions. Broader programming tasks require a separate design and substantially stronger isolation.

There are three independent risks. A proposed program can perform an action outside the task. A permitted calculation can consume too many resources. A calculation can run within every limit and answer the wrong question. Address each risk separately. A container helps with the first two. It cannot decide whether the student meant total minutes or average minutes.

### Data minimization starts before generation

A comma-separated values file, or CSV, stores rows of fields. A header often gives each field a name. CSV can include quoting, commas inside values and line breaks inside quoted fields. Use a parser rather than splitting the input on commas. Even a one-column example benefits from an explicit header and row policy.

The language model needs to know that `minutes` exists and what operations are available. It can choose `sum(minutes)` without seeing any values. The trusted controller can read and validate the rows after checking that proposal. A local model can still retain prompts in logs or receive unnecessary data. Sending less information reduces both exposure and token use.

For this fixture, a row stands for one reading session. A zero means a recorded session with no reading. An empty value means missing data. Treating both as zero changes the interpretation of an average. Reject missing rows until you have a documented policy for them.

The sample includes a maximum of 1,440 minutes per row. That limit follows from our demonstration's one-day reporting rule. It would be inappropriate for a cumulative lifetime field. Constraints belong to the data contract. Copying familiar limits without checking the meaning of a column can silently reject valid data.

A row limit bounds the amount of arithmetic. It does not by itself bound the size of an incoming file. One field can contain millions of characters. In a real upload service, enforce a byte limit before parsing. Bound decompression separately if you allow compressed inputs. The companion reads a fixed small file shipped with the project.

### A number needs a definition

For the four rows, the total is 54 minutes. The mean across recorded sessions is 13.5 minutes. The mean across active sessions is 18 minutes. The maximum is 24. All four answers are defensible responses to slightly different questions. An agent that simply returns “18” has discarded the information needed to judge its work.

Write down the measure, population and unit. A good report might say “54 minutes across four recorded sessions, including one zero.” That sentence lets the reader notice a missing session or a surprising unit. Keep the operation and row count in trusted metadata. A generated explanation should never be the only record of how the number was calculated.

Suppose the exported data contains a repeated row of 18 minutes. The new total is 72. Removing duplicates based on minutes alone would also merge two legitimate sessions with equal lengths. Deduplication needs an identity such as a session identifier or a source event key. This is a business decision outside the arithmetic.

The same principle applies to grouping. A weekly total requires a definition of week, a time zone and a timestamp field. A single column of minutes cannot answer it. A capable agent should say which information is missing. Inventing a date from the order of rows can create a convincing but false report.

### Understand the code before execution

A parser converts source text into a tree that represents its structure. Python calls this an abstract syntax tree, or AST. In the expression `sum(minutes)`, the outer node is a function call. Its target is the name `sum`. It has one positional argument, the name `minutes`, and no keyword arguments.

We will accept precisely that shape with either `sum` or `max`. A different target, another argument, a keyword or an enclosing arithmetic operation fails the check. The parser never evaluates the expression. The result of approval is one of two short strings chosen by our own code.

Why rebuild a program after inspection? Because the renderer can construct a fresh program from trusted pieces. The model's source text stops at the parser. The list comes from converted integers. The operation comes from a fixed set. No other part of the proposed text enters the generated program.

This is closer to a tiny report language than a general Python interpreter. That narrowness makes the policy understandable. Trying to recognise every dangerous feature in a general-purpose language is a poor foundation for executing arbitrary input. A denylist of suspicious words does not establish what a program can actually do.

Parsing also consumes resources. Bound the input length before parsing and handle syntax errors as rejected proposals. If you offer a larger language, consider a dedicated parser with explicit nesting and work limits. Never treat successful parsing as a permission decision.

### What a container contributes

A container runs a process with a configured view of operating-system resources. An image supplies the initial filesystem and program dependencies. A digest identifies a specific image by content. A tag can move between builds. For a repeatable lab, review the image and record its digest before execution.

Ordinary Linux containers share a kernel with their host. A kernel mediates access to processes, files, memory and devices. Shared infrastructure creates residual risk even with careful configuration. For arbitrary untrusted programs, use a dedicated sandbox architecture with stronger isolation, such as an appropriately managed virtual machine. Keep sensitive workloads and credentials elsewhere.

The reference runner is deliberately limited to the two reviewed calculations. Use a disposable lab machine for the optional Docker exercise. Keep personal directories, cloud credentials, container management sockets and other privileged interfaces outside the job. The controller owns the container runtime. Generated programs never receive that authority.

A read-only root filesystem prevents ordinary writes to the image's files. It says nothing about explicitly writable mounts. Our fixture passes the rendered program through standard input. It needs no project mount. There is no reason to make a host directory writable merely to return a number.

The no-network setting removes normal external networking for the job. Local loopback can still exist. Other communication channels depend on mounts, devices and the runtime configuration. Isolating networking does not protect a secret that the controller has already placed in the job's input or environment.

Run with a non-root numeric user. Drop unnecessary Linux capabilities, which divide privileged operations into named authorities. Keep the runtime's default restrictions and prevent processes from gaining additional privileges. Apply the configuration as a group. No individual flag turns an unrestricted program into a safe one.

### A budget has more than one unit

| Resource | Lab limit | Why it exists |
|:--|:--|:--|
| CPU | 0.5 CPU | Share compute |
| Memory | 64 MiB | Bound working data |
| Processes | 16 | Bound task creation |
| Wall time | 8 seconds | End a stalled run |

The numbers are teaching choices for a small interpreter job. A CPU quota of half a processor limits how much processor time a job can obtain over time. It cannot make a waiting process finish. A wall-clock deadline includes waiting and startup. Keep both limits.

A memory cap limits the job's usable memory under the configured runtime. Swap policy and host support matter. In the example, the combined memory and swap limit equals the memory setting. Verify that the host actually enforces the requested controls. If the platform ignores a required control, stop the job before execution.

A process limit reduces pressure from excessive task creation. It also affects runtimes that start helper threads. A reasonable setting for a tiny standard-library program can fail during scientific computing. Profile a trusted representative workload before choosing a limit. Never allow the submitted program to set its own ceiling.

Output deserves its own budget. A program may write faster than the controller can process. Checking length after collecting unlimited output is too late for a general runner. Our generated program prints exactly one bounded integer. A general service needs a streaming byte counter, a termination path and bounded diagnostic retention.

Finally, cleanup needs a deadline and an owner. Timing out a command-line client can leave a container running inside the daemon. Give each job a unique runtime name. Request removal on timeout and verify the outcome. A separate cleanup service should reconcile abandoned jobs if the controller itself crashes.

## Build it

### Step 1 · Turn a proposal into a known program

The companion's `reading.csv` contains the header `minutes` and four rows in this order, 12, 18, 0 and 24. The program reads the file beside its own source. It validates the header, row count and integer range. The expression parser uses structural pattern matching, a Python feature that selects a branch by the shape of a value.

**Listing 4.1** · `analyse.py`

```python
import ast
import csv
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field


class Proposal(BaseModel, extra="forbid"):
    expression: str = Field(max_length=60)


class FakeModel:
    def write(self) -> Proposal:
        return Proposal(expression="sum(minutes)")


def approve(p: Proposal) -> Literal["sum", "max"]:
    tree = ast.parse(p.expression, mode="eval").body
    match tree:
        case ast.Call(
            func=ast.Name(id="sum"),
            args=[ast.Name(id="minutes")],
            keywords=[],
        ):
            return "sum"
        case ast.Call(
            func=ast.Name(id="max"),
            args=[ast.Name(id="minutes")],
            keywords=[],
        ):
            return "max"
    raise ValueError("Unsupported expression")


def load() -> list[int]:
    path = Path(__file__).with_name("reading.csv")
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.reader(f, strict=True)
        if next(reader, None) != ["minutes"]:
            raise ValueError("Wrong header")
        values = []
        for row in reader:
            if len(row) != 1 or len(values) >= 1000:
                raise ValueError("Bad shape")
            value = int(row[0])
            if not 0 <= value <= 1440:
                raise ValueError("Bad minutes")
            values.append(value)
    if not values:
        raise ValueError("Empty")
    return values


def program(p: Proposal) -> str:
    op = approve(p)
    return f"minutes = {load()!r}\nprint({op}(minutes))"


if __name__ == "__main__":
    print(program(FakeModel().write()))
```

**Expected output**

```
minutes = [12, 18, 0, 24]
print(sum(minutes))
```

The output is the proposed job's complete source. The controller has printed it for inspection. It has performed no execution of that source. You can follow every byte back to a fixed template, an approved name or a validated integer.

The first pattern checks the call target, its positional arguments and the absence of keywords. The second changes just the allowed operation. The matching code returns a literal string. Even if the original expression contained extra spacing, the renderer uses its own formatting.

The loader converts fields with Python's integer parser. That parser accepts some spellings beyond plain decimal digits, including surrounding whitespace. If an import specification demands a stricter representation, validate the spelling before conversion. Keep numerical range checks afterwards.

The code rejects an empty dataset for both operations. Mathematically, a sum of no values can be zero. For this reporting task, an empty export is more likely to indicate missing data. Rejecting it prevents a broken import from looking like a week without study.

### Step 2 · Prepare a constrained run

**Runs on your machine.** This listing requires a reviewed Python image already present in a dedicated Docker environment. Set `LAB_IMAGE` in your local environment to its full `python@sha256` digest reference. The companion explains how to inspect the identity. Never substitute an arbitrary script or a host directory for the supplied fixture.

**Listing 4.2** · `runner.py`

```python
import os
import re
import subprocess
from uuid import uuid4

from analyse import FakeModel, Proposal, program
from dotenv import load_dotenv


def command(image: str, name: str) -> list[str]:
    if not re.fullmatch(r"python@sha256:[a-f0-9]{64}", image):
        raise ValueError("Use a reviewed Python image digest")
    return [
        "docker",
        "run",
        "--rm",
        "--pull=never",
        "--name",
        name,
        "--network=none",
        "--read-only",
        "--user=65534:65534",
        "--cap-drop=ALL",
        "--security-opt=no-new-privileges",
        "--pids-limit=16",
        "--memory=64m",
        "--memory-swap=64m",
        "--cpus=0.5",
        "--log-driver=none",
        "-i",
        image,
        "python",
        "-I",
        "-B",
        "-S",
        "-",
    ]


def run(p: Proposal) -> int:
    source = program(p)
    name = "reading-" + uuid4().hex
    args = command(os.environ["LAB_IMAGE"], name)
    try:
        job = subprocess.run(
            args,
            input=source,
            text=True,
            timeout=8,
            stdout=subprocess.PIPE,
            check=True,
        )
    except subprocess.TimeoutExpired:
        subprocess.run(
            ["docker", "rm", "-f", name], check=True, timeout=5
        )
        raise
    if not re.fullmatch(r"[0-9]{1,7}\n", job.stdout):
        raise ValueError("Bad report")
    return int(job.stdout)


if __name__ == "__main__":
    load_dotenv()
    print(run(FakeModel().write()))
```

**Expected output**

```
54
```

The controller passes arguments as a list. It never asks a shell to interpret a string assembled from model output. The regular expression requires a narrow image-reference format. Format validation cannot establish that the image is trustworthy. That choice belongs to the operator who prepared the environment.

The Python flags request isolated mode, avoid bytecode writes and skip automatic site initialization. They simplify the small interpreter environment. The container settings provide the operating-system controls. The trusted template ensures the program contains only the desired calculation. Those responsibilities remain separate.

The deadline covers the Docker command. If it expires, the controller asks the runtime to remove the uniquely named container. A failure during removal also surfaces as an error. Treat that as a cleanup incident. Do not report a numerical answer while the job's state remains uncertain.

The result parser accepts one to seven digits and a newline. The largest possible total is 1,440,000 minutes under our row limits. Seven digits are sufficient. You could tighten the check by comparing the value with the actual row count times 1,440. That would still accept a wrong operation whose answer happens to fit.

### Step 3 · Ask a local model for the expression

**Runs on your machine.** This optional entry point uses your existing local Ollama installation and a locally installed model supporting JSON output. Set `OLLAMA_MODEL` to its installed name. The controller sends the schema hint and the request for a total. It sends no reading rows. The same reviewed Docker setup is required for execution.

**Listing 4.3** · `local.py`

```python
import os

import httpx
from analyse import Proposal
from dotenv import load_dotenv
from runner import run


def suggest() -> Proposal:
    load_dotenv()
    request = {
        "model": os.environ["OLLAMA_MODEL"],
        "temperature": 0,
        "messages": [
            {
                "role": "user",
                "content": (
                    'Return JSON with key "expression". '
                    "Choose sum(minutes) or max(minutes). "
                    "Give the total reading time."
                ),
            }
        ],
        "response_format": {"type": "json_object"},
        "max_tokens": 60,
    }
    reply = httpx.post(
        "http://127.0.0.1:11434/v1/chat/completions",
        json=request,
        timeout=45,
        trust_env=False,
    )
    reply.raise_for_status()
    text = reply.json()["choices"][0]["message"]["content"]
    return Proposal.model_validate_json(text)


if __name__ == "__main__":
    proposal = suggest()
    if proposal.expression != "sum(minutes)":
        raise ValueError("Wrong operation for a total")
    print(run(proposal))
```

**Expected output for an accepted total**

```
54
```

The displayed number assumes the model returned the requested expression. A different proposal can fail validation. The exact comparison in this optional script is deliberately strict. It can reject a harmless formatting variation. A more flexible controller could compare the approved operation with the expected operation after parsing.

The local endpoint follows an OpenAI-compatible request shape. HTTPX sends the request to a loopback address. The response includes a message whose content holds a JSON string. Pydantic validates that inner string separately. A successful HTTP request alone cannot establish that the model returned a valid report proposal.

The script asks for a bounded generation and configures an HTTP timeout. An HTTP inactivity timeout has different semantics from an overall task deadline. A complete agent should budget total elapsed time across generation, validation, execution and cleanup. It should also cap the number of attempts after malformed proposals.

### Step 4 · Decide what counts as success

A useful test dataset distinguishes the allowed operations. With a single row of 54, both sum and maximum return 54. Such a test would allow a broken decision to pass. With our four rows, the sum is 54 and the maximum is 24. A mistaken choice becomes visible.

Now consider a report over two rows, 0 and 24. The total and maximum agree again. That dataset still tests handling of zero. It is poor evidence for correct operation selection. Give each fixture a written reason for existing. This habit will matter when you review a coding agent's tests.

You can also check relationships across datasets. Reordering rows should preserve both the total and the maximum. Appending a positive row increases the total by that value. Appending a smaller row should leave the maximum unchanged. Such checks are called metamorphic tests. They verify a relationship between inputs and outputs without requiring a separate answer for every possible input.

The companion tests intercept the external calls. They inspect the command, verify the generated source and simulate a timeout. These tests can prove the controller requested certain settings. Only an integration run on your lab runtime can establish whether the settings are available and enforced.

### Step 5 · Read an execution receipt

Consider a report with an accepted input of four rows, an operation named sum and a result of 54. The receipt also names the data revision, approved image digest, program fingerprint, exit status and elapsed time. The student needs the first three facts. An operator investigating a disputed report may need the others.

Suppose a second run produces 72. Compare the data revisions first. The program and image fingerprints match. The new receipt shows five accepted rows. An additional reading session is a much better explanation than a change in model behaviour. You can investigate the import without replaying the student's full question.

Now reverse the situation. The data revision matches. The image and program fingerprints match. The output differs. A deterministic integer sum over unchanged inputs should be stable. Check whether the reported revision actually names the bytes used by the job. A file might have changed between validation and execution. Passing a validated snapshot to the job avoids reopening that file later.

A third discrepancy involves the displayed unit. The validated file counts minutes, but the summary says hours. The arithmetic and job environment are both correct. A change to the reporting layer is enough to create a false statement. Put units in the result contract and render them from that contract.

A real receipt should avoid revealing the entire dataset. A digest of a small predictable value can still disclose information through guessing. Keep sensitive identifiers in an appropriate protected store. Expose a short report reference to ordinary users. Give operators access to details only when their job requires it.

Finally, distinguish an observed runtime property from a requested setting. A command containing a memory limit is evidence of what the controller asked for. A runtime inspection can show what configuration was applied. A controlled test with a trusted workload gives additional evidence about behaviour. Keep those three claims separate in any portfolio demonstration.

For this lab, the generated source preview and controller tests provide evidence before Docker runs. The optional container run adds the numerical result on your machine. A production readiness claim would also require isolation review, failure testing and operational controls beyond this small demonstration.

Checked: 15 December 2026. Technical references include [Docker run options](https://docs.docker.com/engine/containers/run/), [Docker security](https://docs.docker.com/engine/security/), [gVisor's security model](https://gvisor.dev/docs/architecture_guide/security/), [Python AST](https://docs.python.org/3.12/library/ast.html), [subprocess handling](https://docs.python.org/3.12/library/subprocess.html) and [Ollama compatibility](https://docs.ollama.com/api/openai-compatibility).

## What goes wrong

### The result is plausible but answers another question

The model chose maximum for a request about totals. Check the approved operation against the user's measure. Keep a fixture where the two answers differ and attach the unit to the report.

### The file imports successfully but the denominator changes

An importer discards zero values when filtering empty rows. Count accepted, missing and rejected rows separately. A legitimate zero must survive filtering. Show the denominator next to any average.

### A job continues after a timeout

The client process stopped while the runtime still owns a container. Track each job by a unique name, request removal and reconcile uncertain states. Keep a separate operator-visible record for failed cleanup.

### A memory limit fails on a different laptop

The runtime reports that a requested control is unavailable. Inspect support before starting. Use a suitable disposable environment or stay with the non-executing source preview. Silently weakening a limit changes the job's risk.

### Diagnostic output becomes part of the answer

A runner merges error messages and numerical output. Keep diagnostics separate, check the exit status and validate the entire expected result. Preserve only a bounded, sanitized explanation on failure.

## Interview corner

**Why use an AST if you already have a container?**

The AST limits what this report language can express. A container limits the runtime environment. Restricting the language makes the intended calculation easier to inspect and test.

**How do you protect a CSV from unnecessary model access?**

Send only the schema and the allowed operations when they are sufficient. Validate rows inside a trusted component. Pass the minimum needed data to an isolated job and return a bounded aggregate.

**Can you guarantee arbitrary generated Python is safe inside Docker?**

No. A shared kernel and runtime configuration leave residual risk. Use stronger isolation for untrusted workloads, remove sensitive access and prefer narrow operations whenever they solve the problem.

## Recap

- Define the measure, unit and included population before computing.
- Keep raw rows out of model requests when a schema suffices.
- Rebuild a tiny program from approved values.
- Limit runtime authority, resources, output and cleanup time.
- Verify calculation meaning separately from successful execution.

## Workbook pointer

Exercises: Workbook 7, Chapter 4.
