# 4 · Idiomatic Python

## What you will build

A reading club sends a hundred thousand lines of page counts. The first invalid count is on line 81,006. You’ll build a reader that can report the exact line, release the file after an early exit and produce the first few results without loading everything into memory. Then you’ll add a timing or tracing hook without editing the reader’s core logic.

## Java bridge

> Translate Java’s try-with-resources to Python’s `with` statement. Both give cleanup a clear scope. A Python context manager can also represent a temporary setting or a transaction.
>
> Java streams and Python iterators both allow you to consume a sequence gradually. A Python generator lets you write the producer as an ordinary-looking function that pauses at `yield`. A Python decorator can replace the function a name refers to. A Java annotation usually provides metadata for some other mechanism to interpret.

## Concepts

### Start with the caller’s next decision

A missing input file calls for a different response from a bad number inside it. A reader could choose another path for the first error. For the second, they need a line number and an explanation. The program should make that distinction available to the layer that can act on it.

An **exception** is an object representing a failure or other exceptional condition. Raising it interrupts the current path. Python searches outward for a matching handler. Along the way, it leaves active scopes and runs applicable cleanup code. The **traceback** records the sequence of calls involved.

Read an unfamiliar traceback in two passes. Find the final exception type and message first. Then walk back through the frames to the nearest line you control. A frame holds the context for a particular execution of a function. The deepest library frame can explain what failed. Your frame can explain why that input reached it.

A custom exception hierarchy gives callers choices about how broadly to respond. A command may handle any expected reading failure and print a short message. An editor might handle a bad count specially so it can highlight a particular line. Both can use the same parser.

Keep the `try` block small. If you want to catch a conversion failure, put the conversion inside it. A later calculation might raise the same exception type for an entirely different reason. A broad block can give the reader a convincing but false diagnosis.

An `else` block after an exception handler runs when the protected block finishes normally without an early transfer of control. A `finally` block provides cleanup when control leaves, including most returns and exceptions. A return inside `finally` can suppress an earlier return or failure. Keep cleanup focused on cleanup.

### Know who owns the resource

Opening a file requests an operating-system resource. Reading a few lines and dropping the last visible reference does not express when that resource should close. A context manager gives the code a definite boundary.

At entry, the manager’s `__enter__` method supplies the value bound after `as`. At exit, `__exit__` receives information about any active exception. It can suppress that exception by returning a true value. Ordinary file handling closes the file and lets failures continue.

The most important design question is ownership. If your function opens a path, it usually owns the file and should close it. If your function receives an already-open stream, the caller may still want to read it afterward. A function accepting an iterable of text lines needs no power to close the file at all.

This separation gives you cheap tests. A file, a list of strings and an in-memory text stream can all supply lines. The parser can work with any of them. Only the layer that opens the path needs to understand the filesystem.

### Distinguish a collection from a cursor

An **iterable** can supply an iterator. An **iterator** remembers the next item to produce. The function `iter` asks for an iterator. The function `next` requests one item. Exhaustion normally raises `StopIteration`, which a `for` loop handles on your behalf.

A list can supply a fresh iterator for each loop. An iterator typically returns itself when passed to `iter`. Two consumers sharing one iterator therefore take turns advancing the same position. A second loop can see nothing because the first loop already reached the end.

A generator function contains `yield`. Calling it creates a generator object. The body starts when the consumer asks for an item. At each yield, the producer hands back a value and keeps its local state. The next request resumes just after that yield.

That timing changes where exceptions occur. A function may appear to have returned successfully when all it supplied was a generator. The malformed line remains undiscovered until somebody requests it. Surround the consumption step with the handler that needs to respond.

Lazy evaluation means postponing work until a result is requested. It can reduce memory use and avoid reading unnecessary data. It can also postpone evidence that the file is invalid. A five-line preview proves something about those five lines. A complete import needs a stronger rule.

## Build it

**Checked: 14 December 2026** · Chapter folder `ch04`

### 1 · Translate a failure and keep its cause

The input consists of one nonnegative integer per line. Count lines from one because that matches the numbers an editor shows. Keep the underlying conversion error available for debugging.

**counts.py**

``` python
from collections.abc import (
    Iterable,
    Iterator,
)


class ReadingError(Exception):
    pass


class BadCount(ReadingError):
    def __init__(
        self, line: int, reason: str
    ) -> None:
        self.line = line
        super().__init__(
            f"line {line}: {reason}"
        )


def counts(
    lines: Iterable[str],
) -> Iterator[int]:
    for line, raw in enumerate(
        lines, start=1
    ):
        try:
            value = int(raw.strip())
        except ValueError as exc:
            raise BadCount(
                line, "need integer"
            ) from exc
        if value < 0:
            raise BadCount(
                line, "negative count"
            )
        yield value


def main() -> None:
    stream = counts(
        ["12", "0", "twelve"]
    )
    print(next(stream))
    print(next(stream))
    try:
        print(next(stream))
    except BadCount as exc:
        print(exc)
        print(
            type(exc.__cause__).__name__
        )


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
12
0
line 3: need integer
ValueError
```

The parser tells the application what the user can correct. The `from exc` clause keeps the original exception as the direct cause. A developer can inspect the conversion failure without asking the user to understand Python internals.

Negative numbers take a different path. Converting negative three to an integer succeeds. The business rule rejects the result. There is no conversion exception to chain in that case. Keeping those decisions separate helps when the format changes.

Catching the exception outside the generator ends this particular iteration. You cannot repair the third line and expect the same failed generator to continue at line four. If the product needs every error in one report, design a producer that yields a success or a failure record per line.

One more detail matters for real imports. Python’s `int` accepts spellings such as a leading plus sign and underscores between digits. A file format may demand decimal digits only. Converting successfully proves the converter accepted the text. The file format still owns its own grammar.

### 2 · Close the file even when you stop early

The standard library supplies a temporary directory that cleans itself up on exit. This listing creates a private sample file there. You can run it repeatedly without touching an existing reading log.

**preview_counts.py**

``` python
from itertools import islice
from pathlib import Path
from tempfile import TemporaryDirectory

from counts import BadCount, counts


def main() -> None:
    with TemporaryDirectory() as folder:
        path = (
            Path(folder) / "counts.txt"
        )
        path.write_text(
            "12\n4\nbad\n",
            encoding="utf-8",
        )
        with path.open(
            encoding="utf-8"
        ) as source:
            preview = list(
                islice(counts(source), 2)
            )
            print(preview, source.closed)
        print(source.closed)

        try:
            with path.open(
                encoding="utf-8"
            ) as full:
                print(sum(counts(full)))
        except BadCount as exc:
            print(exc, full.closed)


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
[12, 4] False
True
line 3: need integer True
```

The expression with `islice` constructs a limited iterator. The surrounding `list` drives it far enough to collect two items. The third line has never been converted. A file object may buffer bytes ahead internally, but the parser has made no decision about that line.

The next block reopens the file and tries to calculate the entire sum. Python must finish calculating the argument before calling `print`. The failure prevents a total from appearing. By the time the handler runs, the inner context has already closed the file.

Consider an alternative design that returns `counts(source)` from inside the file’s `with` block. The caller receives a generator connected to a closed file. A reliable fix is to consume the generator within the block. Another is to make the generator itself open the file and yield from inside the block.

The latter choice transfers some responsibility to the caller. A consumer that stops early can leave a suspended generator holding the file. Use an explicit context around the consumer when prompt cleanup matters. The visible scope in this example makes the ownership easy to audit.

### 3 · Combine small iterator tools

The module `itertools` provides operations that work on streams. Imagine a report that groups consecutive days by book. A reader can return to a book after visiting another one. The distinction between consecutive groups and global totals matters.

**runs.py**

``` python
from itertools import (
    chain,
    groupby,
    pairwise,
)


def main() -> None:
    days = chain(["A", "A"], ["B", "A"])
    for title, group in groupby(days):
        size = sum(1 for _ in group)
        print(title, size)
    print(list(days))

    pages = [12, 18, 17, 25]
    jumps = [
        b - a for a, b in pairwise(pages)
    ]
    print(jumps)


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
A 2
B 1
A 1
[]
[6, -1, 8]
```

The two inputs join without first creating a larger list. The first group ends when the book changes. The final A starts a new group. A dictionary of totals would answer a different question about the entire period.

A group and its parent share the underlying iterator. Consume a group before advancing the outer loop. If you need it later, save the items now. Holding several group iterators for later use can leave you with empty groups.

`pairwise` produces overlapping neighbours. Four observations yield three changes. The negative change records a reader moving backwards. If you sum only positive changes, the result describes forward movement. Subtracting the first position from the last describes net movement. Naming the measure is part of implementing it correctly.

The standard library’s `functools` module works with callables. Its `partial` function can bind some arguments in advance. That is useful when a consumer wants a function with fewer parameters. Its `wraps` helper solves a different problem, preserving information about a function when another function surrounds it.

### 4 · Trace a call while preserving its signature

A decorator receives the function created by a definition and returns the object that will occupy its name. In the common single-decorator case, `@trace` above a definition has the effect of assigning `total = trace(total)` after creating the function.

The type parameter `**P` stands for the wrapped function’s parameter list. The type `R` stands for its result. The wrapper can forward both positional and named arguments while keeping the original calling contract visible to a checker.

**trace_calls.py**

``` python
from collections.abc import Callable
from functools import partial, wraps


def trace[**P, R](
    fn: Callable[P, R],
) -> Callable[P, R]:
    @wraps(fn)
    def wrapped(
        *args: P.args, **kwargs: P.kwargs
    ) -> R:
        print("start", fn.__name__)
        try:
            return fn(*args, **kwargs)
        finally:
            print("end", fn.__name__)

    return wrapped


@trace
def total(
    pages: int, *, copies: int
) -> int:
    return pages * copies


def main() -> None:
    double = partial(total, copies=2)
    print(double(7))
    print(total.__name__)


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
start total
end total
14
total
```

When Python defines `total`, the decorator creates a wrapper. The wrapper remembers `fn` after the outer function has returned. A function that keeps access to names from its enclosing function is called a **closure**.

When `double(7)` runs, the partial object supplies the keyword argument. The wrapper prints a start line and calls the original function. The result is ready to return when `finally` prints the end line. Only then can the caller print fourteen.

The helper `wraps` copies useful metadata and exposes the original function through `__wrapped__`. Tools that inspect signatures can often follow that reference. The type parameters solve a separate problem for static analysis. Metadata alone does not give a checker a precise signature.

An ordinary wrapper around a generator function would record the creation of the generator. It would finish before the first line was processed. To time the actual reading, measure the consuming loop. The same distinction will return with asynchronous functions in Chapter 6.

### 5 · Give imports a stable home

A **package** groups related modules under a common name. A regular package has an `__init__.py` file. It can be empty. The file runs when the package is first imported, so the quiet-import rule still applies.

For a small application, place project metadata in the root. Place the importable code inside `src/reading_room` and keep tests in a sibling `tests` directory. The extra level separates importable modules from scripts and project configuration.

Here is a complete demonstration of the import path. It creates a tiny regular package in a temporary folder and loads a module by its fully qualified name. The subprocess starts inside the source folder solely to demonstrate resolution.

**package_demo.py**

``` python
from pathlib import Path
from subprocess import run
from sys import executable
from tempfile import TemporaryDirectory


def main() -> None:
    with TemporaryDirectory() as folder:
        src = Path(folder) / "src"
        pkg = src / "reading_room"
        pkg.mkdir(parents=True)
        (pkg / "__init__.py").touch()
        module = pkg / "report.py"
        module.write_text(
            "print(__package__)\n",
            encoding="utf-8",
        )
        run(
            [
                executable,
                "-m",
                "reading_room.report",
            ],
            cwd=src,
            check=True,
        )


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
reading_room
```

The `-m` option asks Python to locate the module by import name and use it as the entry point. That gives the module a package context. A sibling import such as `from .counts import counts` can then resolve the leading dot relative to its package.

For a lasting project, let a build backend describe how to install the package. One route is to run `uv init --lib reading-room-demo` in a separate parent directory. Inspect its generated project file and source directory. Run `uv sync` from that new project before importing its package. Keep this separate from the examples folder.

An editable installation lets Python find the source while you continue editing it. The value of a source layout becomes clear when somebody forgets to include a package. A test that accidentally imports a nearby file may pass even though the installed project lacks it. Testing an installed package makes that mistake easier to detect.

### A production trace · The line that never reached the report

A report generator shows one hundred successful rows and an empty error summary. The stored source contains a malformed row at position 101. The developer insists the parser always raises a useful error. The reviewer can reproduce the missing error without changing the parser.

The first consumer uses a limited iterator to collect the preview. It consumes a hundred rows and stops. A second consumer expects the remaining rows, but the function that owned the file has already returned. Depending on the surrounding code, the next read can fail on a closed resource or never be attempted.

Follow the three lifetimes separately. The file lives inside its context. The generator lives as long as someone holds it. The report request lives until a response goes back to the reader. Those lifetimes overlap only during part of the operation. Passing a generator across the wrong boundary separates the computation from the resource it needs.

A corrected preview response can say “100 rows shown, remainder unchecked.” A complete audit must continue reading after the last displayed row. It can keep only the first hundred accepted records while counting later successes and collecting a bounded sample of errors. A million invalid rows need not produce a million error messages in memory.

Suppose the product promises an exact error count but only the first ten examples. One possible producer reports a value or a failure record for each source line. The consumer increments counters and stores ten failures. That design makes a malformed row ordinary report data. A failure to read the file itself remains exceptional because the scan cannot finish.

That distinction changes what the response can promise. An audit completing with ten rejected rows is a completed audit. A disconnected storage device halfway through the scan produces an incomplete audit. Preserve both the overall completion state and the per-row outcomes.

### A decorator can also move the failure boundary

A service wraps its importer with a decorator that records duration and success. The importer returns an iterator. A trace shows “success in 0.2 ms” for a book that takes eight seconds to read. The real processing begins after the trace closes.

The wrapper timed a function call exactly as written. That call constructed a generator object. The reader expected the event to describe the entire scan. Moving the trace around the consuming loop aligns the event with the promised result. A complete event should appear only when the consumer reaches the intended end.

There are cases where you really do want the shorter measurement. A lazy data pipeline can spend significant time planning a query before executing it. Recording planning and execution as separate phases makes both observations useful. Name them explicitly so a dashboard cannot confuse the two.

You may see a related issue with stacked decorators. With an outer trace around an inner cache, the trace observes every request, including cache hits. With the cache outside the trace, a hit returns before the tracing wrapper runs. Both orderings are legal. They measure different populations.

The cache itself also creates a lifetime. A memoized function keeps references to previous arguments and results. An unbounded cache over unique book texts can keep entire documents alive. A cached mutable result can be changed by one consumer and returned later to another. Caching a pure calculation on a small immutable key is easier to reason about.

An iterator is an especially poor shared cached result. The first caller can exhaust it. The next caller receives the same object at its final position. If the output is small and immutable, a tuple of results can be a more useful cached value. If the output is enormous, revisiting the source may be the better trade.

The common review question is simple. Which exact operation starts the clock, and which exact event entitles the application to declare success? Answering it usually reveals what should own the resource, where errors belong and whether an iterator can safely escape.

A final question concerns partial output. A program that writes each accepted line directly into a report can leave a plausible-looking file after a failure. For a local report, writing to a temporary file and replacing the destination after successful completion can preserve the previous version. Keep the temporary file on the same filesystem when you rely on an atomic rename.

## What goes wrong

### A successful preview precedes a failed import

**Clue.** Two displayed rows look correct but the full job fails later. **Cause.** The preview requested only two values. **Repair.** Label a preview as partial and consume the entire stream before declaring complete success.

### A generator returns nothing on the second pass

**Clue.** The total is correct but the detail report is empty. **Cause.** The first pass consumed the iterator. **Repair.** Reopen a repeatable source, collect a bounded list or compute both outputs during one pass.

### A handler hides a programming error

**Clue.** A typo produces a misleading “bad file” message. **Cause.** A broad handler caught unrelated failures. **Repair.** Protect only the operation that can raise the expected error. Chain the original exception when translating it.

### A decorated function loses its name

**Clue.** Several handlers appear as `wrapped` in diagnostics. **Cause.** The decorator returned a replacement without copying metadata. **Repair.** Apply `wraps` to the inner function and preserve the type signature as well.

## Interview corner

### 1 · When does a generator raise an input error?

Usually when the consumer asks for the problematic item. Creating the generator leaves its body suspended, so a handler around creation alone misses the failure.

### 2 · Why choose a context manager over a finalizer?

A visible block defines when cleanup happens even on early exit. A finalizer depends on object lifetime and interpreter behaviour, which may extend beyond the operation.

### 3 · What does a decorator change?

It can replace the object bound to a name during definition. The replacement can run code on each call, retain state or return another kind of object.

## Shelf step

Preserve the source filename and visible line number when reporting malformed input. Keep parsing independent of the code that opens a book. A test should be able to pass a few strings directly to the parser.

A preview may stop after three sections. A successful import must account for the complete document. Later, a database transaction will let you undo work if the last section fails. Until then, distinguish what you have seen from what you have validated.

## Recap

- Classify exceptions by the action available to a caller.
- Keep the original cause when translating an exception.
- Give resources a visible owner and a cleanup boundary.
- A lazy producer can fail long after its creation.
- Preserve metadata and types when wrapping a function.

## Workbook pointer

Exercises: Workbook 1, Chapter 4.
