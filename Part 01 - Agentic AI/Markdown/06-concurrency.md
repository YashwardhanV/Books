# 6 · Concurrency

## What you will build

A dashboard needs a title from each of six reading-room branches. One branch is slow and another sometimes fails. You’ll let requests overlap, put a limit on active work and decide what should happen to the other requests when one fails. You’ll also learn why an asynchronous function can freeze an entire service and when a thread or separate process helps.

## Java bridge

> A Java virtual thread can suspend around supported blocking operations while the runtime schedules other work. In ordinary Python `asyncio` code, you mark the places where a coroutine can yield control with `await`. Blocking the event-loop thread can delay every other task on that loop.
>
> A Java `CompletableFuture` can represent a result that arrives later. An asyncio task also represents a running or scheduled operation with a future result. A Python coroutine object starts one step earlier. Creating it alone leaves the work unscheduled.

## Concepts

### A schedule you can draw on paper

Imagine three requests. Each performs two milliseconds of local work, waits a hundred milliseconds for a reply, then performs another two milliseconds of local work. With strictly sequential execution, three complete requests require about 312 milliseconds.

Now imagine a single worker starting the second request while the first waits. The first three setup steps finish at times two, four and six milliseconds. Replies become available around times 102, 104 and 106. The worker can finish the three final steps around time 108.

The worker still performs twelve milliseconds of local processing. The gain comes from overlapping waiting periods. Real networks, queueing and scheduling add variation. The arithmetic describes a possible schedule under stated assumptions. It gives you a way to recognize which part of a measured program deserves attention.

**Concurrency** means several operations can make progress over overlapping intervals. **Parallelism** means several operations actually execute at the same moment. A single event-loop thread can coordinate thousands of waiting operations while executing Python work for only one task at a time.

Now change the example. Each request requires a hundred milliseconds of uninterrupted Python computation and almost no waiting. The same event loop has three hundred milliseconds of work to perform. Writing `async` before the function definition creates no extra processing capacity.

### Four objects worth keeping separate

A coroutine function begins with `async def`. Calling it produces a coroutine object. That object represents a computation that can suspend and resume. Awaiting a coroutine lets the current task run it and wait for its result.

A **task** wraps a coroutine and schedules it on an event loop. The **event loop** keeps track of work that can run, timers and events such as a socket becoming readable. When a running task suspends, the loop can give another ready task a turn.

An **awaitable** is an object you can use with `await`. Coroutines and tasks qualify. An awaitable that already has its result may complete immediately. An `await` expression gives an opportunity to suspend. It makes no guarantee that another task will run at that exact line.

The top-level function `asyncio.run` creates and manages a loop for a normal script, runs the supplied coroutine and handles shutdown. A notebook or web framework may already own a running loop. There you generally await work inside the existing context. Trying to start another loop in the same running thread produces an error.

### Ownership determines failure behaviour

Suppose a dashboard needs all six titles to produce a synchronized report. A missing title makes the entire report unusable. Continuing the other requests may waste work. Another dashboard may display the five available titles with a warning beside the missing one.

Both policies are sensible. Choose the policy before choosing the concurrency primitive. A **task group** owns a set of related tasks within a block. Leaving that block waits for them. An ordinary child failure cancels unfinished siblings and the group waits for cleanup before reporting failures together.

The function `gather` collects results in input order. With its default settings, the first propagated failure reaches the caller while other submitted awaitables can continue. With `return_exceptions=True`, failures appear among the results. That mode shifts responsibility to the caller to inspect every result.

**Cancellation** is a request to stop at a suitable suspension point. It gives a coroutine a chance to release resources. It cannot erase an email already delivered or a database transaction already committed. A timeout on the caller’s side also leaves open the possibility that a remote operation succeeded.

### Three separate limits

A concurrency limit answers how many operations may be active together. A rate limit answers how many may begin during a time interval. A deadline answers how long an operation may take before you give up waiting. None of these implies either of the others.

With four slots and an average duration of ten milliseconds, an idealized steady stream could finish around four hundred operations per second. If each operation takes a second, the same four slots complete around four per second. A limit of four active requests cannot enforce a service quota of ten requests per second.

A **semaphore** manages a fixed number of available permits. Entering acquires one and leaving returns it. With two permits, a third entrant waits. Holding the permit only around the resource you want to protect leaves unrelated work free to proceed.

One more limit often hides in the client library. An HTTP connection pool controls the connections the client can use. A hundred tasks with two available connections can spend most of their deadlines waiting inside that pool. Bound the workload at the layer where you can observe it.

## Build it

**Checked: 14 December 2026** · Chapter folder `ch06`

### 1 · See where control changes hands

This demonstration uses an event so the order depends on an explicit signal. An event starts unset. Waiting on it suspends a task until someone sets it. The short sleep with zero delay gives another ready task a chance to run.

**handoff.py**

``` python
import asyncio


async def branch(
    ready: asyncio.Event,
) -> str:
    print("branch started")
    await ready.wait()
    return "Trees"


async def main() -> None:
    ready = asyncio.Event()
    work = branch(ready)
    print("created")
    task = asyncio.create_task(work)
    await asyncio.sleep(0)
    print("releasing")
    ready.set()
    print(await task)


if __name__ == "__main__":
    asyncio.run(main())
```

**Expected output**

``` text
created
branch started
releasing
Trees
```

The first line appears after the call to `branch` because the call created a coroutine without running its body. Scheduling it creates a task. The main task then suspends. Under the default event loop used here, the branch reaches its wait before the release.

A real application should coordinate dependencies with explicit signals. Sleeping for an estimated number of milliseconds in the hope that a worker has finished creates a timing-dependent test. Here the event controls whether the branch can finish. The sleep merely exposes a scheduling turn.

Calling `await branch(ready)` before anything can set the event would leave the only task waiting for itself. Whenever a program seems stuck, find the event each participant needs and identify who still has a chance to produce it.

### 2 · Decide whether partial results have value

The branch labelled B fails on purpose. An asynchronous helper returns a string for the other branches. The failure describes an unavailable source, so the caller can choose a visible fallback.

**partial_report.py**

``` python
import asyncio


async def title(code: str) -> str:
    await asyncio.sleep(0)
    if code == "B":
        raise LookupError("closed")
    return f"Branch {code}"


async def main() -> None:
    codes = ["C", "B", "A"]
    replies = await asyncio.gather(
        *(title(c) for c in codes),
        return_exceptions=True,
    )
    for code, reply in zip(
        codes, replies, strict=True
    ):
        if isinstance(
            reply, LookupError
        ):
            print(code, "unavailable")
        elif isinstance(
            reply, BaseException
        ):
            raise reply
        else:
            print(code, reply)


if __name__ == "__main__":
    asyncio.run(main())
```

**Expected output**

``` text
C Branch C
B unavailable
A Branch A
```

The star expands the generated coroutines into separate arguments. Results correspond to the input positions even when operations finish in another order. That property lets you pair codes and results without a global dictionary of mutable state.

Only the failure the product understands becomes “unavailable.” Other failures propagate. Silently converting an unexpected programming error into a missing title would leave a dashboard that looks plausible while hiding a defect.

The use of `BaseException` covers results representing cancellation as well as ordinary exceptions. A broad catch around the whole application would carry very different consequences. Here the purpose is to re-raise unhandled failures, preserving the caller’s ability to respond.

### 3 · Cancel related work together

This time every part is required. One task opens a resource and signals that it has started. The second waits for that signal and then fails. The first task has a `finally` block so you can see when cleanup runs.

**together.py**

``` python
import asyncio


async def slow(
    started: asyncio.Event,
) -> None:
    try:
        started.set()
        await asyncio.Event().wait()
    finally:
        print("slow cleaned up")


async def broken(
    started: asyncio.Event,
) -> None:
    await started.wait()
    raise ValueError("bad branch")


async def main() -> None:
    started = asyncio.Event()
    try:
        async with (
            asyncio.TaskGroup() as group
        ):
            group.create_task(
                slow(started)
            )
            group.create_task(
                broken(started)
            )
    except* ValueError as errors:
        print(
            "failures",
            len(errors.exceptions),
        )


if __name__ == "__main__":
    asyncio.run(main())
```

**Expected output**

``` text
slow cleaned up
failures 1
```

The slow task waits on an event nobody sets. The failing sibling gives the group a reason to cancel it. Cleanup runs before the exception handler reports the failure. That ordering matters when a caller wants to start a replacement job using the same resources.

A group can contain several failures if tasks fail close together or during cleanup. Python represents related failures in an exception group. The `except*` syntax handles the matching portion. Unmatched failures continue outward. The number printed here counts direct members of this simple matching group.

The word `async` before `with` means entering or leaving the context may itself require waiting. A task group must be able to suspend while its children finish. An asynchronous HTTP client similarly needs an opportunity to close its connections.

### 4 · Put waiting inside the budget

A deadline can include the queue or start after a slot becomes free. These two choices answer different promises. An end user usually experiences both delays. The following example deliberately occupies the only permit.

**deadline.py**

``` python
import asyncio


async def main() -> None:
    limit = asyncio.Semaphore(1)
    async with limit:
        try:
            async with asyncio.timeout(
                0.02
            ):
                async with limit:
                    print(
                        "unexpected entry"
                    )
        except TimeoutError:
            print(
                "queue deadline reached"
            )
    async with limit:
        print("permit available")


if __name__ == "__main__":
    asyncio.run(main())
```

**Expected output**

``` text
queue deadline reached
permit available
```

The inner attempt cannot acquire a second permit. The timeout cancels the wait and translates its own cancellation into `TimeoutError` as the context exits. That is why the handler belongs outside the timeout block.

The second successful acquisition checks a useful property. The original permit came back when the outer manager exited. A manually managed counter would need equivalent cleanup on every exceptional path.

Twenty milliseconds here makes the demonstration short. It offers no production recommendation. Choose a service deadline from the experience you promise the caller. Reserve time for queueing, work, cleanup and a useful error response. Cancellation and cleanup can extend elapsed time beyond the requested timeout.

### 5 · Reuse an asynchronous HTTP client

HTTP is a request and response protocol. A client asks for a resource and receives a status code, headers and often a body. HTTPX’s `AsyncClient` provides awaitable operations. A **transport** performs the underlying exchange. A mock transport can supply replies entirely inside your process.

The following client requests six branch names. A local handler keeps track of active calls. The URL uses a reserved test domain and the mock handles every request. No internet service is involved.

**branches.py**

``` python
import asyncio

import httpx


class Branches:
    def __init__(self) -> None:
        self.active = 0
        self.peak = 0

    async def reply(
        self, request: httpx.Request
    ) -> httpx.Response:
        self.active += 1
        self.peak = max(
            self.peak, self.active
        )
        try:
            await asyncio.sleep(0)
            return httpx.Response(
                200,
                text=request.url.path,
            )
        finally:
            self.active -= 1


async def fetch(
    client: httpx.AsyncClient,
    limit: asyncio.Semaphore,
    code: int,
) -> str:
    async with asyncio.timeout(2):
        async with limit:
            response = await client.get(
                f"/{code}"
            )
            response.raise_for_status()
            return response.text


async def main() -> None:
    fake = Branches()
    limit = asyncio.Semaphore(2)
    transport = httpx.MockTransport(
        fake.reply
    )
    async with httpx.AsyncClient(
        transport=transport,
        base_url="https://branch.test",
        timeout=1.0,
    ) as client:
        jobs = [
            fetch(client, limit, n)
            for n in range(6)
        ]
        print(
            await asyncio.gather(*jobs)
        )
    print(
        "peak",
        fake.peak,
        "left",
        fake.active,
    )


if __name__ == "__main__":
    asyncio.run(main())
```

**Expected output**

``` text
['/0', '/1', '/2', '/3', '/4', '/5']
peak 2 left 0
```

Read the output as two independent observations. The six paths verify the association between inputs and results. The peak and final count describe resource use with the default scheduling in this example. A test checking only the titles could miss an accidentally removed semaphore.

The mock can verify which path the client requested, which status the code handles and how your scheduling works. It does not exercise a real socket or enforce the network transport’s individual timeouts. A separate integration test is needed to study network behaviour.

HTTPX distinguishes connection, read, write and pool timeouts. A read timeout concerns waiting for data during a read operation. A remote server might keep supplying small pieces without ever finishing the entire response within your overall budget. The surrounding asyncio timeout expresses a separate end-to-end expectation.

The client lives outside the loop so requests can share its connection pool during real use. Constructing a client for every item discards that opportunity. Closing the client belongs to the owner that knows when all related requests have finished.

The semaphore limits active work but the list still creates six coroutines at once. Replace six with six million and the waiting work itself can occupy substantial memory. A bounded queue and a fixed set of consumers can limit how far the producer gets ahead.

### 6 · Move blocking work away from the loop

A traditional blocking function holds its calling thread until it finishes. The helper `asyncio.to_thread` can run such a function in a worker thread. A separate process can run CPU-heavy Python code independently. The next example demonstrates both mechanisms with deliberately small jobs.

**workers.py**

``` python
import asyncio
from concurrent.futures import (
    ProcessPoolExecutor,
)
from pathlib import Path
from tempfile import TemporaryDirectory


def squares(stop: int) -> int:
    return sum(
        n * n for n in range(stop)
    )


async def work(
    path: Path, pool: ProcessPoolExecutor
) -> None:
    text = await asyncio.to_thread(
        path.read_text, encoding="utf-8"
    )
    loop = asyncio.get_running_loop()
    value = await loop.run_in_executor(
        pool, squares, int(text)
    )
    print(text, value)


def main() -> None:
    with TemporaryDirectory() as folder:
        path = Path(folder) / "n.txt"
        path.write_text(
            "5", encoding="utf-8"
        )
        with ProcessPoolExecutor(
            1
        ) as pool:
            asyncio.run(work(path, pool))


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
5 30
```

Run this program as a saved script. A worker may need to import the main module. The guard prevents a newly started worker from recursively starting another pool. The function is at module level so the worker can locate it.

The arithmetic includes zero through four. Starting a process to compute thirty costs far more than doing this tiny calculation locally. A real measurement must include worker startup, transferring inputs, receiving results and shutting workers down. Reusing a pool across larger jobs can change the balance.

In the standard CPython 3.12 build, the **global interpreter lock**, or GIL, normally permits one thread at a time to execute Python bytecode in an interpreter. Many blocking I/O operations release it. Some numerical libraries release it while running native computations. Threads remain useful even when pure Python arithmetic gains little from them.

Separate worker processes have separate interpreters and memory. Inputs and outputs normally need a serializable representation. Copying a giant array into several processes can erase any computation gain. Choose the smallest unit of work that repays the transfer overhead.

Cancellation of the awaiting task does not forcibly stop a function already running in another thread. Give blocking operations their own timeout or cooperative stopping rule. Otherwise a caller can leave while a worker continues holding a resource.

### Capacity planning · Where did those 600 milliseconds go?

A reader reports that a title lookup took 640 milliseconds. The remote service reports a response time of 40 milliseconds. Both measurements can be accurate. The service starts its clock when it accepts the request. Your application may have held the request in several queues before the service saw it.

Suppose forty operations arrive together. Four permits are available. Each operation holds a permit for sixty milliseconds, including local work. In the simplest schedule, the first four finish after sixty milliseconds. The last four wait through nine groups before their own work begins. Their queue delay alone reaches 540 milliseconds.

Doubling the permits could shorten that delay if the remote service has spare capacity. If it can handle only four operations at a time, the additional requests merely move into a less visible queue. Measure time waiting for a local slot, time acquiring a connection, time awaiting a response and time processing the result.

Consider a retry policy that launches two more attempts after every timeout. Forty logical requests could become 120 attempts precisely when a dependency has the least spare capacity. A retry needs a remaining deadline and a reason to believe another attempt can help. Repeating a malformed request rarely helps.

A bounded queue gives a producer a useful signal. Once the queue fills, an awaited put can suspend until a consumer makes room. This is **backpressure**. The downstream limit reaches the producer before the application allocates work for every remaining item.

An application serving interactive requests might choose a different response when the queue is full. It can decline additional work promptly and let callers decide when to try again. A background importer can often wait. The important choice is what happens when demand exceeds capacity for longer than a brief burst.

Use several measurements when reviewing an experiment. Throughput counts completed operations per unit time. Latency measures how long one operation takes. The 95th percentile describes a duration at or below which roughly 95% of observations fell. A low average can hide a small population waiting far longer.

Record failures alongside latency. An overloaded client that drops slow requests may report a better average for the surviving successes. Include requests that timed out in the outcome counts. A faster successful minority is poor evidence of a better experience for everyone.

The first change after measurement might be smaller than adding workers. If the permit covers an expensive formatting step after the response has arrived, releasing it earlier could help. If formatting itself exhausts the CPU, moving the permit can simply expose that next limit. Repeat the same workload and compare the whole request.

During a slowdown, compare counts at the start and end of the queue. If completed work stays flat while waiting work grows, a longer timeout alone merely lets more callers accumulate. Look for the resource holding the permits before deciding how to respond.

## What goes wrong

### A request freezes every other request

**Clue.** Unrelated timers fire late whenever one handler runs. **Cause.** The loop thread performed a blocking call or long calculation. **Repair.** Use an asynchronous client, offload suitable blocking I/O or move substantial CPU work to a measured worker strategy.

### A coroutine was never awaited

**Clue.** Python warns about an unawaited coroutine and a request never appears. **Cause.** Calling an asynchronous function created work without starting it. **Repair.** Await it directly or give it an owner such as a task group.

### Active requests exceed the limit

**Clue.** The counter reaches six despite a limit of two. **Cause.** Each call constructed its own semaphore. **Repair.** Pass one shared limiter to the operations competing for the same resource. Remember that separate server processes have separate memory.

### A deadline expires but the work keeps running

**Clue.** The client sees a timeout while a background worker completes a write. **Cause.** Stopping the wait did not reverse a remote effect. **Repair.** Give repeated requests a stable operation identifier and check the outcome before retrying a write.

## Interview corner

### 1 · When would you choose a task group?

When the parent owns a related set of operations and an ordinary child failure should stop unfinished siblings. Exiting the scope waits for cleanup.

### 2 · Why use a semaphore if the client has a connection pool?

They limit different resources. A semaphore can bound the entire protected operation, including extra processing. A connection pool manages the client’s available connections.

### 3 · Why can an asynchronous program still run slowly?

It can spend time in blocking code, overloaded queues, slow dependencies or heavy Python computation. Measure wait time separately from local processing before adding concurrency.

## Shelf step

Separate reading a local file, parsing text and waiting for database operations. Decide which layer owns each timeout. A deadline covering an import should account for waiting to start. A parser with a large input needs a size or work limit even if it never touches the network.

Choose an all-or-nothing outcome for a single book import. Cancelling related tasks can stop additional work. A database transaction will protect the stored result. Those mechanisms solve different halves of the problem.

## Recap

- Overlap waiting time where operations are independent.
- Give scheduled tasks an owner responsible for completion and cleanup.
- Put the queue inside a deadline when callers experience that delay.
- Limit active requests separately from the volume of waiting work.
- Match threads, processes and asynchronous I/O to measured costs.

## Workbook pointer

Exercises: Workbook 1, Chapter 6.
