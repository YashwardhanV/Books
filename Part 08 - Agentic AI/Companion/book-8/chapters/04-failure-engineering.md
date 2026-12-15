# 4. Failure engineering

## What you will build

A search slows during an import. Every waiting request tries again. Soon even simple questions are timing out. You will build a deterministic recovery simulation with an overall deadline, a limited retry and a circuit breaker. You will then follow a fictional incident from the first symptom through a blameless postmortem. The goal is to preserve useful service while giving the dependency room to recover.

## Java bridge

> A Java caller can stop waiting for a Future while the underlying work continues. An interrupt is a request that cooperating code must handle. The same distinction matters in Python. A timeout protects the caller's waiting time. You still need to know whether the downstream work stopped, completed or left an uncertain result.

## Concepts

### Start with the failure the reader saw

At 09:00, an import begins rebuilding a study index. At 09:02, a voice question takes several seconds. The agent eventually says it cannot find a rule. At 09:04, readers asking unrelated text questions report the same problem.

The phrase “cannot find” makes this sound like a content issue. A closer look reveals that the index never returned a result. The agent translated a timeout into an empty list. The answerer interpreted the empty list as evidence that the library contained no matching rule.

A useful first repair preserves the difference between an empty result and an unavailable service. A second repair limits how long a request can wait. A third prevents repeated calls from making an overloaded dependency even slower. Each repair addresses a separate failure.

**Failure engineering** begins by deciding how the system should behave when a necessary condition stops holding. You can rarely guarantee that every dependency will respond. You can define what the reader will see, how much work you will spend and which effects must remain impossible.

### Classify the first broken contract

A **contract** describes the inputs a component accepts and the result or error it promises. A model planner might promise one of four routes. A retriever might promise a result list with a collection revision. A tool might promise one authorized operation.

A model failure can be a malformed response, an unsupported claim or an invalid plan. The surrounding service may receive a perfectly ordinary response from the model server. A structural validator can catch malformed data. Evidence checks and evaluations help identify semantic mistakes.

A tool failure occurs when a selected operation cannot fulfil its contract. The record may have changed since approval. A requested operation may be unavailable. A permission denial may be the correct behaviour for the tool even though the user's larger task remains unfinished.

A retrieval failure concerns the evidence path. The index may be stale, a reference missing or the ranking poor. Searching again with a more precise key can help a ranking problem. Repeating the same search cannot repair an unpublished revision.

An infrastructure failure occurs in resources such as connections, processes, disks or queues. You may first notice it inside a tool span. Preserve the observed operation and the suspected underlying cause separately until you have evidence for both.

| Observation | Likely next check | Initial response |
|---|---|---|
| Unknown route | Planner contract | Clarify or repair once |
| Permission refused | Reader scope | Respect denial |
| Missing reference | Collection revision | Report missing support |
| Connection wait | Pool occupancy | Limit work |

A single request can involve several failures. An index timeout can trigger a bad fallback, followed by an unsupported answer. Fixing the index improves availability. Fixing the fallback protects readers when the next dependency fails.

### Decide whether another attempt could help

A **transient** problem may clear within the useful lifetime of the request. A brief connection interruption is a candidate. A permanent validation failure usually needs a change in the request or data. The same invalid arguments will produce the same rejection.

Ask three questions before retrying. Is the problem likely to change soon? Is repeating the operation safe? Is there enough time and capacity left for a useful result? A negative answer should usually end the retry path.

When a planner returns malformed data, a constrained repair attempt may help. Give the model a concise explanation of the missing field and the allowed choices. Keep the original task and applicable permissions unchanged. Cap the number of corrections and validate the result again.

An unsupported factual answer needs a different response. More fluent generation cannot create missing evidence. Return to retrieval if there is a specific untried source. Otherwise qualify the answer or decline the unsupported part.

A denial deserves particular care. The agent must never interpret a rejected request as an invitation to find another route around policy. A fallback must preserve the same identity, scope and permission checks as the original operation.

### Give the whole question a deadline

A **timeout** limits how long a particular wait can take. A **deadline** specifies the latest instant at which a result remains useful. Passing a shared deadline through the request prevents several individually reasonable waits from consuming an unreasonable total.

Suppose a spoken question has a 1,500 millisecond target. Reserve 250 milliseconds for verification and first audio. Planning uses 300 milliseconds. That leaves 950 milliseconds for all remaining retrieval and generation work. A 1,000 millisecond retrieval timeout already exceeds the available time.

Working backwards helps. Allow at most 250 milliseconds for an optional schedule lookup. Reserve 700 for the answer. If the lookup fails, you still have time to return a useful message. These numbers illustrate a design choice for a fictional service.

Inside one process, use a monotonic clock to calculate remaining time. Pass each operation the smaller of its own cap and the remaining budget. Subtract any planned delay before starting a retry. A deadline check performed only at the beginning of a large loop can become stale.

Across processes, local monotonic clock values do not share a universal origin. Use a transport's deadline support or a carefully defined remaining duration. Account for time spent in transit and queues. A worker picking up an expired task should avoid expensive new work.

### Understand uncertain outcomes

Imagine the agent saves a bookmark. The database commits it, but the response disappears. The caller observes a timeout. From that observation alone, the caller cannot tell whether the bookmark exists.

An operation is **idempotent** when repeating the same intended request leaves the relevant state equivalent to performing it once. Reading an immutable card is a straightforward example. Inserting a fresh bookmark with a generated identity on every attempt can create duplicates.

An **idempotency key** identifies one intended operation across attempts. The caller chooses it once. The receiving service associates it with the authenticated owner, operation and a fingerprint of the arguments. A repeated matching request can return the recorded result.

The service needs a consistent way to store the effect and its record. If a process crashes after creating a bookmark but before recording the key, duplicates remain possible. For local database work, one transaction can often include both changes.

External operations may require reconciliation. That means checking the destination's authoritative state before deciding what to do next. If the destination cannot confirm the result, preserve an explicit unknown state. Tell the reader that confirmation is pending. Avoid claiming either success or failure without evidence.

### Keep retries from multiplying

A **retry** repeats an operation after a failure. A request can pass through several layers that each implement their own retry policy. If the agent, tool client and database wrapper each allow three total attempts, one request can cause 27 database attempts.

This multiplication is especially harmful during overload. The dependency already has insufficient capacity. Repeated work increases the queue, causing more requests to miss their deadlines. A policy intended to improve reliability can turn a brief slowdown into a long incident.

Choose one layer that understands the operation and its remaining budget. Give it responsibility for the overall attempt count. Account for retries performed automatically by lower layers. Report both logical operations and physical attempts.

**Backoff** means waiting before trying again. Exponential backoff increases the delay after consecutive failures, often up to a cap. **Jitter** adds controlled randomness so many clients do not wake together. A fixed delay is useful in a deterministic test. Many simultaneous production callers need more care.

A service-wide retry budget limits additional work across requests. For example, allow ten retry attempts during a window with 100 initial calls. Once the allowance is spent, additional requests take a fallback. The exact ratio depends on your dependency's capacity and recovery characteristics.

### Let a failing dependency rest

A **circuit breaker** remembers recent failure information and temporarily rejects new attempts. The closed state permits ordinary calls. The open state rejects them quickly. The half-open state allows limited probes to check whether the dependency has recovered.

The breaker needs a defined signal. Count dependency failures such as timeouts. Avoid counting an ordinary empty search or a correctly enforced permission refusal as a sign of service illness. Otherwise a series of unusual questions could block healthy readers.

Choose a scope that matches the failure. An unavailable optional export service should have little effect on reading existing notes. A breaker shared across all tools can turn one failure into a complete outage. A breaker created separately for every request remembers too little to help.

A small application might open after a few consecutive failed operations. A busier service may prefer a failure fraction over a rolling window with a minimum sample size. A single failed request out of one gives a dramatic percentage and weak evidence.

After the cooldown, permit a limited number of probes. If every waiting request probes at once, the recovering dependency may immediately fail again. Coordinate access to the probe state in concurrent systems. A successful probe can reopen ordinary traffic gradually.

### Offer a reduced service honestly

A **fallback** is an alternative path chosen when the preferred path fails. A **degraded mode** is a reduced set of capabilities the service can still provide. A fallback might serve a previously verified public chapter. A degraded mode might allow browsing while pausing research.

For a question about the current retention policy, a stale schedule could mislead a reader. If the product allows historical information, label the exact revision and time. A clear temporary failure is safer when freshness is essential.

For a two-part comparison, one verified result may still help. “The text rule says seven days. The voice schedule is temporarily unavailable.” That wording preserves the useful fact and makes the missing portion explicit. A partial response should have its own outcome.

Streaming requires extra care. Readers may have heard an answer before verification finishes. If a later step fails, retracting text in a visual interface cannot undo spoken audio. Verify material claims before speaking them. A brief progress message can acknowledge a delay without committing to an answer.

## Build it

*Checked: 15 December 2026 · Python timing simulation and recovery references. See the source notes.*

### Use a clock you can reproduce

This program models time with integer milliseconds. The fake model represents an operation that needs a known duration. When the allowed time is shorter, the simulation charges only the allowed wait and marks the attempt unsuccessful.

Each logical read receives 250 milliseconds. One attempt can wait at most 150. A second attempt starts after a fixed 30 millisecond pause if room remains. Two consecutive failed logical reads open the circuit for 500 milliseconds.

The circuit is deliberately single-threaded. The first call admitted after the cooldown acts as the probe. There is no real sleeping, network cancellation or cross-process coordination. This lets you inspect the arithmetic before connecting a real client.

Run `uv run python code/ch04/recover.py` from the book directory.

```python
from dataclasses import dataclass


@dataclass
class Breaker:
    failures: int = 0
    resume_at: int = 0

    def allow(self, now: int) -> bool:
        return now >= self.resume_at

    def finish(self, now: int, ok: bool) -> None:
        self.failures = 0 if ok else self.failures + 1
        self.resume_at = now + 500 if self.failures >= 2 else 0


def fake_model(needed: int, limit: int) -> tuple[int, bool]:
    return min(needed, limit), needed <= limit


def read(
    start: int, delays: tuple[int, ...], circuit: Breaker
) -> tuple[str, int]:
    if not circuit.allow(start):
        return "open", 0
    spent = 0
    for i, delay in enumerate(delays[:2]):
        wait = 30 if i else 0
        room = 250 - spent - wait
        if room <= 0:
            break
        used, ok = fake_model(delay, min(room, 150))
        spent += wait + used
        if ok:
            circuit.finish(start + spent, True)
            return "verified", spent
    circuit.finish(start + spent, False)
    return "degraded", spent


if __name__ == "__main__":
    state = Breaker()
    for t in (0, 300, 600, 1100):
        times = (400, 200) if t < 1000 else (40,)
        print(t, *read(t, times, state))
```

**Expected output**

```text
0 degraded 250
300 degraded 250
600 open 0
1100 verified 40
```

### Reconstruct the timeline

The first request begins at zero. The operation wants 400 milliseconds. Its cap is 150, so the caller spends 150 before timing out. The second attempt must reserve 30 for waiting. That leaves 70 of the original 250.

The second operation wants 200 milliseconds. It receives only 70. The total is 150 plus 30 plus 70, exactly 250. The request ends in degraded mode. The breaker records one failed logical read despite two failed attempts.

The next request begins at 300. It follows the same path and finishes at 550. The breaker records the second failure and sets its next eligible time to 1,050. Notice that the cooldown begins at completion. Starting it at request arrival would shorten the period of rest.

At 600 a request arrives while the breaker is open. It spends zero simulated milliseconds with the dependency. A real service would still spend a little time checking the breaker and constructing a response. The zero describes dependency wait alone.

At 1,100 the cooldown has expired. The fixture supplies an operation requiring 40 milliseconds. It succeeds and resets the failure count. The next request can try the dependency normally.

### Test the boundary between success and failure

The companion includes an attempt requiring 151 milliseconds followed by one requiring 70. The first misses its cap by one. The second completes exactly at the remaining deadline. The program accepts equality, giving a verified result after 250 milliseconds.

Another test checks 1,049 and 1,050. A request just before the cooldown ends receives the open result. A request at the boundary may proceed. Choosing an explicit rule prevents an off-by-one error from hiding in a time comparison.

The simulation assumes nonnegative durations, ordered calls and a prepared list of attempts. A real implementation must validate configuration and handle overlapping requests. The fake operation returns success based only on timing. Real success also requires checking the returned data.

### Move from arithmetic to a live dependency

Choose a client whose connection and read behaviour you understand. A connection timeout limits one stage. A per-read timeout may restart whenever more bytes arrive. A server sending occasional bytes can keep such a request alive longer than your total budget.

Keep an outer deadline and propagate cancellation when supported. Release connections and other resources on every return path. If downstream work continues after cancellation, measure that residual work. Limit concurrent operations so abandoned calls cannot consume the entire worker pool.

A **bulkhead** isolates capacity for one type of work. You might give imports a smaller pool than interactive reads. Even if imports fill their allocation, the reading path retains some capacity. Choose the split from observed demand and test what happens when both groups are busy.

Limit queue length as well. A queue can smooth a short burst, yet an unbounded queue simply stores work that may expire before execution. Prefer a clear busy response when new work cannot finish within its useful lifetime.

### Write a postmortem someone can act on

A **postmortem** is a written account of an incident, its impact, the conditions that produced it and the actions that should reduce recurrence. A blameless account describes decisions using the information available at the time. It can still assign clear responsibility for follow-up work.

Here is a complete short example using fictional data. All times refer to the same local clock. The figures describe an illustrative service, separate from the four simulated calls.

**Impact.** Between 09:02 and 09:14, the service accepted 600 questions. Ninety ended with a misleading missing-source message and thirty timed out completely. The remaining 480 returned supported answers. The affected fraction was 120 divided by 600, or twenty percent.

**Detection.** At 09:04, a reader reported that an existing chapter had disappeared. The web error alert stayed quiet because the missing-source messages used successful transport responses. At 09:06, an engineer found long connection waits in a trace.

**Timeline.** The scheduled import began at 09:00. Interactive connection waits rose at 09:02. The first complaint arrived two minutes later. At 09:08, the operator paused new import batches. Existing work drained. At 09:14, interactive waits returned to the usual range.

**Contributing conditions.** Import and interactive reads shared twenty connections. The import could acquire all twenty. Two layers independently retried timeouts. The search adapter converted exhausted attempts into an empty result. The dashboard grouped temporary notices with supported answers.

**Why the decision made sense earlier.** The team initially shared the pool to simplify a small deployment. Previous imports involved a tenth of the current collection. Earlier tests ran imports and reader traffic at different times. The larger overlapping workload exposed an assumption those tests never examined.

**What helped.** The operator could pause future import batches without discarding completed work. A saved trace identified connection acquisition as the longest wait. These capabilities shortened the investigation and allowed recovery without rebuilding the collection.

**Corrective actions.** The retrieval owner will preserve timeout outcomes by the next release. The infrastructure owner will isolate import capacity within a week. The evaluation owner will add a concurrent import scenario before the next full collection rebuild. The on-call owner will alert on degraded reader outcomes.

**Verification.** Replay the same synthetic workload during an import. Require zero false missing-source messages. Check that the agreed interactive latency target holds, the import still progresses and the total attempt count stays within budget. Attach the measured result to each action before closing it.

**Remaining uncertainty.** Only a sample of request traces survived. The team can establish the wait pattern and the recorded outcomes. It cannot establish how many affected readers tried again through a different interface. The report keeps that question open.

### Close the loop on the repair

A postmortem earns its value when a later release can demonstrate changed behaviour. Preserve a small fixture where a timeout and a genuine empty search produce distinct outcomes. Add a separate load test for the pool because a unit test cannot establish capacity under contention.

Compare the corrected version with the original using the same arrival pattern. If reader latency improves because imports have stopped entirely, you have moved the problem. Measure import progress and completion alongside the interactive path.

Record who can activate the degraded mode and how normal service resumes. A temporary switch left active for days can become a second incident. Give manual mitigations a review time and an owner.

## What goes wrong

### Every layer waits for its full timeout

The request takes several times the advertised limit. Inspect the remaining budget at each boundary. Pass a single deadline down the call chain and include backoff, queue waits and final rendering in the calculation.

### A timeout creates two bookmarks

An operation finished after its caller stopped waiting. Look up the original operation identity before attempting another write. Store the idempotency record with the effect where possible. Reconcile uncertain external outcomes before promising completion.

### The breaker opens on ordinary user errors

The dependency is healthy, but a burst of missing records blocks later reads. Separate domain outcomes from infrastructure failures. Count only signals that indicate the dependency needs time to recover.

### Recovery causes another outage

Every process probes at the same instant and immediately fills the connection pool. Limit concurrent probes, vary retry timing and gradually restore traffic. Inspect aggregate attempts across instances as well as each instance's local counter.

### A fallback silently changes the answer

A stale schedule appears as current because both responses use the same template. Carry freshness and source revision through the fallback. Decline the current-policy claim when no acceptable fresh evidence exists.

## Interview corner

**Why might a retry reduce reliability?**

It adds work while a dependency may already be overloaded. Several retrying layers multiply attempts. I retry safe transient operations within a shared deadline and a limited service-wide allowance.

**What is the difference between a timeout and a circuit breaker?**

A timeout limits waiting for one operation. A circuit breaker uses recent outcomes to decide whether another operation should start. Together they limit wasted time and repeated pressure.

**How do you write a blameless report with accountability?**

I document observed impact, contributing conditions and the context behind earlier choices. Each corrective action gets an owner, a review date and a measurable completion condition.

## Shelf step

Preserve a distinct result for a missing chapter, a denied read and an unavailable index. Connect each to an appropriate user message. Keep the same meaning across spoken output and the source card. A timeout must never become a claim about the contents of the library.

Give the research path a shared deadline and count attempts inside the existing trace. Start with an idempotent read. Keep write recovery separate until you can reconcile its effects. Decide which capabilities remain available during an index outage.

Keep a short incident record from a controlled failure on synthetic data. Link its first broken operation to a regression case. Chapter 5 expands this thinking to situations where every service responds promptly but the requested behaviour itself could cause harm.

## Recap

- Preserve the first broken contract and the final reader impact.
- Spend one deadline across attempts, waits and final delivery.
- Resolve uncertain effects before repeating a write.
- Limit pressure with bounded retries, isolated capacity and controlled probes.
- Give every postmortem action a measurable verification step.

## Workbook pointer

Exercises: Workbook 8, Chapter 4.
