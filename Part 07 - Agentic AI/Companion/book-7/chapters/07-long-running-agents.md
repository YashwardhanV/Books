# 7. Long-running agents

## What you will build

A student asks for a study note from each of three chapters. Your worker finishes the first note and disappears. Another worker must finish the remaining two without creating duplicates. You will store completed work in SQLite, deliver a job through Redis Streams and reclaim a pending delivery. Then you will examine the harder case where a remote system changes state just before your worker crashes.

## Java bridge

> An ExecutorService can run work after a request returns. Its in-memory queue disappears with the Java process. A database transaction can preserve completed work beyond that process. A message broker can give unfinished work to another consumer. In this chapter, SQLite records the results and Redis coordinates deliveries. The important question is which system knows enough to recover each step.

## Concepts

### Separate the conversation from the job

A chat request normally ends when the application sends a reply. A long task may need to survive a closed browser, a restarted service or a user who comes back tomorrow. Give it an identity independent of the chat connection. The application can return that identifier immediately and offer a way to inspect progress.

A **job** is the durable description of a requested outcome. A **step** is a unit of work within it. An **attempt** is one execution of a step. A **delivery** is a message that asks a worker to process work. The same job can have several deliveries. The same step can have several attempts.

Imagine job J7 covers three chapters called A, B and C. The first delivery reaches worker One. It completes A and stops. Worker Two receives the unfinished delivery and processes B and C. The student should see one job with three results. The operator should see two attempts at completing the job.

A stable identifier also helps when the initial request loses its response. If the student presses Submit twice, the service needs to decide whether the second request repeats the first. An application-level idempotency key can express that intention. Store it with the authenticated owner and a fingerprint of the requested work.

**Idempotency** means repeated application has the same intended effect as one application. Setting a note's title to a known value can be idempotent. Appending another copy of a note usually is not. Generating a fresh random job ID on every retry gives the service no way to recognise repeated intent.

### The harness owns the loop

A **harness** is the code around the model that manages state, tools, limits and execution. It decides what the model sees next. It checks proposals, runs approved operations and records the resulting state. A long-running harness also decides how to restart when temporary memory disappears.

Keep the durable record separate from the model's working context. The record can contain the job owner, input revision, current status, completed step identifiers, output references and remaining budget. The model may need only the next page, the current goal and a short summary of previous decisions.

Consider a book with 100 chapters of 2,000 tokens each. Replaying every earlier chapter at every step would send 2,000 times the sum of one through 100 tokens. That is 10,100,000 tokens before instructions and outputs. Sending each chapter once uses 200,000 content tokens. The difference comes from repeated history.

A rolling summary can reduce context but introduce drift. A statement copied from one summary into another can lose its source. Store the original evidence separately and attach stable references to important claims. Rebuild the working context from the record when a worker resumes. Never let a model-written summary become the only record of an approval.

A **tool registry** maps approved names to implementations and policies. An entry can specify an argument schema, permission requirement, time limit, cost estimate and retry behaviour. A read-only lookup can often be repeated safely. A publication operation requires a stronger recovery strategy.

The registry should also identify the meaning of a tool version. Suppose a queued job expects a search tool that returns page numbers. A deployment changes the tool to return paragraph offsets. Replaying the old plan could produce wrong citations. Version the contract and migrate, reject or restart incompatible work deliberately.

### Budget across attempts

A task budget can include model tokens, tool calls, wall time and retries. If a worker resets all counters after every crash, a failing job can consume unbounded resources. Persist the meaningful limits with the job. Decide which limits apply across the whole job and which apply to one attempt.

Suppose the job may spend 9,000 generated tokens. The first attempt uses 2,100 for A. The next attempt should see at most 6,900 remaining. If B and C run concurrently, both workers could read that balance and each decide to spend 5,000. Use an atomic reservation before issuing work.

A reservation sets aside capacity for a particular attempt. On completion, reconcile it with measured usage. If the worker crashes before receiving usage information, the amount spent may be unknown. Keep the reservation until you can reconcile it or apply a documented conservative policy. A fresh attempt cannot assume that the lost response cost nothing.

Persist absolute deadlines using a trusted clock appropriate for the system. Within a running process, a monotonic clock measures elapsed intervals without jumping backwards after a wall-clock adjustment. A monotonic reading from one machine is generally unsuitable as a durable timestamp for another. Store a deadline another worker can interpret.

When budget runs out, return a meaningful state. A student can use two finished notes and decide whether to continue. A vague failure that discards completed work wastes both time and trust. Mark incomplete results clearly and show the last verified step.

### A checkpoint should answer a recovery question

A **checkpoint** is durable information that lets a later attempt continue safely. It can be a saved position, an output row or a record of an external effect. The right form depends on what a future worker needs to know.

For a strictly sequential import, “finished through chapter 7” can be enough if all earlier results are committed together with that position. For parallel processing, chapter 9 may finish before chapter 8. A single highest chapter number would skip a gap. A set of completed identifiers is safer.

In our demonstration the output row itself is the checkpoint. Its primary key contains the job and page index. A successful transaction records the value and completion together. A later worker can look for that key. There is no separate in-memory counter to synchronize.

A **transaction** groups database changes into one commit or rollback. Suppose you first update the progress counter and then write an output in another transaction. A crash between them records progress without the note. Reversing the order creates another problem if the output can be appended twice. Store logically related changes atomically where possible.

The identity of the input matters. Page index one means B only while the page list stays fixed. If a new page appears at the beginning, index one changes meaning. A real job should record an immutable input manifest or include document revision and stable page identity in the key.

### The queue and the ledger

A queue lets a producer submit work and a background worker receive it later. A broker manages delivery. The durable result store acts as a ledger of what actually finished. The broker cannot infer that a note was committed merely because a worker received a message.

Redis Streams stores ordered entries under a stream key. A consumer group coordinates workers reading that stream. Each consumer has a name. When a consumer reads a new entry through the group, Redis normally tracks it as pending until the consumer acknowledges it.

The **pending entries list** records deliveries that still await acknowledgment. If a worker disappears, another worker can claim entries that have been idle long enough. Claiming changes ownership of a delivery. It cannot stop an old worker that is slow or temporarily disconnected.

| Moment | Result store | Delivery |
|:--|:--|:--|
| Received | Empty | Pending |
| A committed | A | Pending |
| Reclaimed | A | New owner |
| B and C committed | A, B, C | Pending |
| Acknowledged | A, B, C | Settled |

The acknowledgment tells the group that processing of that entry is complete. It does not necessarily delete the underlying stream entry. Retention and trimming are separate concerns. Trimming too early can remove the payload a recovering worker needs. Plan retention around the maximum reasonable recovery interval.

The example uses `XREADGROUP` to receive new work, `XPENDING` to inspect unfinished deliveries, `XAUTOCLAIM` to reclaim idle work and `XACK` to acknowledge completion. Our demonstration needs Redis 6.2 or a compatible later implementation for automatic claiming.

### Plan for duplicate work

When a worker commits a result and crashes before acknowledgment, the broker may deliver the work again. This is the classic window behind at-least-once processing designs. A repeated delivery should encounter the existing result and finish without creating another visible copy.

A unique key can protect stored results while duplicate computation still happens. Two workers can both see an absent row and call a model. One inserts first. A uniqueness constraint prevents a second row. You still paid for two generations, and their text may differ. Choose the committed row as the visible result.

Some workloads justify a lease. A lease assigns work to an owner for a limited time. An active worker renews it. If the lease expires, a replacement can take ownership. A paused old worker may later resume. To prevent stale writes, give each ownership change an increasing fencing number. The destination must actually reject older numbers.

A lease alone cannot guarantee exclusive external effects. A remote service may know nothing about your ownership numbers. Prefer a destination that accepts a stable idempotency key or lets you query the status of an earlier operation. Otherwise, a timeout can leave an uncertain outcome requiring manual reconciliation.

## Build it

### Step 1 · Commit one result at a time

Open `code/ch07`. The first program needs only Python's standard library. It creates a temporary SQLite database, generates three predictable notes and deliberately raises an exception after the first commit. A second call opens the same database. A third repeats the completed request.

**Listing 7.1** · `checkpoint.py`

```python
import sqlite3
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory

PAGES = ("A", "B", "C")


class FakeModel:
    def label(self, page: str) -> str:
        return "note-" + page


def process(db: Path, job: str, crash: bool = False) -> list[str]:
    with closing(sqlite3.connect(db, timeout=3)) as con:
        con.execute(
            "CREATE TABLE IF NOT EXISTS notes("
            "job TEXT, i INTEGER, value TEXT,"
            "PRIMARY KEY(job,i))"
        )
        for i, page in enumerate(PAGES):
            key = (job, i)
            seen = con.execute(
                "SELECT 1 FROM notes WHERE job=? AND i=?", key
            ).fetchone()
            if seen:
                continue
            value = FakeModel().label(page)
            with con:
                con.execute(
                    "INSERT OR IGNORE INTO notes VALUES(?,?,?)",
                    (*key, value),
                )
            if crash and i == 0:
                raise InterruptedError("after commit")
        rows = con.execute(
            "SELECT value FROM notes WHERE job=? ORDER BY i",
            (job,),
        )
        return [r[0] for r in rows]


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        db = Path(tmp) / "work.db"
        try:
            process(db, "J7", crash=True)
        except InterruptedError as error:
            print(error)
        print(process(db, "J7"))
        print(process(db, "J7"))
```

**Expected output**

```
after commit
['note-A', 'note-B', 'note-C']
['note-A', 'note-B', 'note-C']
```

The connection opens inside `closing` so it closes when the function exits. The inner connection context commits the insert on success and rolls back on failure under the selected transaction behaviour. The deliberate exception occurs after that block. Moving it inside would demonstrate a different crash window.

The lookup uses placeholders for the job and index. The result insertion uses the same identity. The primary key keeps a single row for each pair. In this narrow table the conflict policy ignores duplicate inserts. A broader schema should target the intended uniqueness conflict explicitly so other data errors remain visible.

The final query orders by page index. Completion order and reading order can differ. Even if a later version computes C before B, the student still needs A, B and C in source order. A query without an explicit ordering gives you no reliable presentation contract.

The two printed lists are identical. Output equality alone cannot prove that the first row survived. The companion test opens the database immediately after the simulated interruption and checks that exactly one row exists. It also processes another job to confirm that job identities remain separate.

The temporary directory disappears when the program exits normally. This is a laboratory fixture. A deployed worker must use a persistent database accessible to its replacement. A per-container file on a discarded filesystem will vanish with the worker. For workers on different hosts, use an appropriate shared transactional service.

### Step 2 · Recover a pending Redis entry

This second listing requires a dedicated local Redis instance on the loopback address. It creates a uniquely named stream and deletes that test stream during cleanup. Both workers are represented by different consumer names in one Python process. The deliberate exception simulates the loss of the first attempt.

**Listing 7.2** · `queue_lab.py`

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from uuid import uuid4

from checkpoint import process
from redis import Redis


def demo(r: Redis) -> None:
    stream = "demo:" + uuid4().hex
    group = "notes"
    with TemporaryDirectory() as tmp:
        db = Path(tmp) / "work.db"
        r.xgroup_create(stream, group, id="0", mkstream=True)
        try:
            r.xadd(stream, {"job": "J7"})
            batch = r.xreadgroup(
                group, "first", {stream: ">"}, count=1
            )
            mid, data = batch[0][1][0]
            try:
                process(db, data["job"], crash=True)
            except InterruptedError:
                print(
                    "pending", r.xpending(stream, group)["pending"]
                )
            claimed = r.xautoclaim(
                stream, group, "second", 0, "0-0"
            )
            new_id, fields = claimed[1][0]
            if new_id != mid:
                raise ValueError("Wrong delivery")
            print(process(db, fields["job"]))
            print("ack", r.xack(stream, group, new_id))
        finally:
            r.delete(stream)


if __name__ == "__main__":
    with Redis(
        host="127.0.0.1",
        port=6379,
        decode_responses=True,
        socket_timeout=3,
    ) as conn:
        demo(conn)
```

**Expected output**

```
pending 1
['note-A', 'note-B', 'note-C']
ack 1
```

The group starts at the beginning of our empty stream. The producer appends job J7. The first reader requests entries never delivered to the group. Its delivery remains pending after the simulated interruption. The pending count is one because the unit of delivery is the whole job.

The second consumer claims the pending entry. The minimum idle time is zero solely because this controlled demonstration has stopped the first attempt. Using zero in a live system can make workers steal each other's active jobs. Choose a threshold from actual processing times and renewal behaviour. Track unusually old pending entries.

The claim response includes a cursor and claimed messages. The program expects one message in a fresh stream. A real recovery loop must handle empty results, follow the scan cursor and account for differences across Redis versions. Limit each recovery batch so new work still receives attention.

The second attempt reads the same database and finishes the missing notes. The acknowledgment count of one means the named entry was removed from the group's pending list. It says nothing about the contents of the notes. The database and its tests provide that evidence.

The cleanup block deletes the unique fixture stream even if the demonstration fails. A production worker should preserve unresolved work for recovery. Keep test cleanup separate from the behaviour you intend to deploy.

### Step 3 · Locate the crash window

Suppose the worker stops before the first insert. The database has no completed row. Repeating the local calculation is safe. If it stops after the insert commits, the database contains the result. A later attempt can skip that page. If it stops after all rows commit but before acknowledgment, the next delivery can acknowledge after verifying completeness.

Now replace a local insert with a remote action that creates a shared study sheet. The service accepts the request. Its response disappears before the worker saves the returned identifier. On restart, the local database shows no completed action. Repeating the request can create a second sheet.

Give the action a stable key derived from the job, operation and input revision. Supply that key to a service that recognises it. On retry, the service can return the existing result. If it offers a status lookup, use it to reconcile the original request. If neither feature exists, preserve the unknown state and request review before another creation.

A related problem occurs when accepting jobs. The service writes a job row and then tries to publish a queue entry. A crash between those steps leaves a job with no delivery. A transactional outbox records the job and a pending publication event in the same database transaction.

A separate publisher reads unsent outbox entries and submits them to the broker. It marks an event sent after publication. A crash between publishing and marking can still cause duplicate messages. The consumer's stable job identity handles that case. The outbox addresses lost intent without promising exactly one delivery.

### Step 4 · Decide how the worker stops

A user cancels J7 while B is running. Persist a cancellation request and check it before starting C. If B is a read-only computation, the worker can discard a late result according to policy. If B has already created an external artifact, cancellation requires a separate decision about that artifact.

Some failures deserve retries. A temporary connection failure may recover. Invalid input usually needs correction. A permanently denied resource needs a permission decision. Put a limit on retries and increase the delay between them. Add a little random variation so many workers do not retry simultaneously after an outage.

After repeated failure, move the job into an operator-visible state with its last safe checkpoint and a concise reason. A dead-letter queue is a place for work that ordinary processing could not finish. It needs an owner and a replay procedure. Moving failures into an unattended list merely hides them.

The broker's own durability depends on configuration. Redis snapshotting and append-only persistence have different tradeoffs. A worker recovery demonstration cannot prove survival of a broker or disk failure. Maintain a durable job ledger, reconcile missing deliveries and test recovery from the failure modes you claim to support.

### Step 5 · Make progress understandable after a restart

A progress display says “67 percent done”. The reader expects two of three notes to exist. The worker actually finished two model calls, one of which produced an unusable result. Counting attempts as completed work has made the progress indicator unreliable.

Choose the unit that the user can verify. For a job promising three cited notes, count a note only after the text and its source pass validation and commit. Track attempts separately for diagnosis. A retry can increase the attempt count while leaving student-visible progress unchanged.

Suppose A is complete, B requires a source review and C is waiting. A status view can display one finished note, one blocked source and one remaining note. If the steps are independent, the worker may proceed with C. If C depends on B, the reason for waiting belongs in the job record.

A single percentage can also misrepresent time. The first two chapters might each contain 500 tokens while the last contains 20,000. Two of three completed outputs is a truthful count. It gives poor evidence that two thirds of the elapsed time has passed. Avoid promising a finish time until you have useful measurements.

Recovery needs a reconciliation rule for conflicting status. A worker can write a result and crash before updating a separate progress display. Derive the count from committed rows when practical. Otherwise update both records in one transaction or repair the display from the authoritative results.

The same distinction applies to job completion. A delivery may have been acknowledged while the last artifact remains inaccessible because of a storage error. Check the artifact identities and their availability before advertising success. If your service supports partial completion, label the missing pieces explicitly.

An operator looking at a restarted job should be able to answer three questions quickly. Which durable results exist? Which attempt currently owns unfinished work? Which event would permit the next transition? Those answers make a stalled job diagnosable even when the original process and conversation are gone.

Checked: 15 December 2026. See [SQLite transactions](https://docs.python.org/3.12/library/sqlite3.html), [group reads](https://redis.io/docs/latest/commands/xreadgroup/), [automatic claims](https://redis.io/docs/latest/commands/xautoclaim/), [acknowledgments](https://redis.io/docs/latest/commands/xack/) and [Redis persistence](https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/).

## What goes wrong

### The restarted worker begins at page one

The checkpoint lived in process memory or an ephemeral directory. Store outputs under durable job and input identities. Verify that a separately started process can see the committed row.

### A job disappears after a worker crash

The worker acknowledged receipt before committing the result. Move acknowledgment after the durable outcome. Keep the operation idempotent because a crash can still happen between commit and acknowledgment.

### Two workers keep reclaiming the same task

The idle threshold is shorter than normal work. Inspect processing times, renewal behaviour and pending ages. Use a sensible threshold and enforce ownership at the destination where necessary.

### A resumed job spends its full budget again

The remaining allowance lived only in a local variable. Persist reservations and reconcile them across attempts. Include nested model calls and retried operations in the same accounting.

## Interview corner

**What does a checkpoint need to contain?**

Enough durable evidence to determine which work is complete for a particular input. A committed result keyed by job and source revision can be more useful than a single progress number.

**Why can a queue deliver the same job twice?**

A worker may finish and lose its acknowledgment. The broker cannot see the committed result. A later worker must recognise and safely handle the repeated delivery.

**How would you recover a timed-out external write?**

Look up the original action or repeat it with a destination-supported idempotency key. When the outcome cannot be established, preserve uncertainty and require reconciliation before another attempt.

## Recap

- Jobs, steps, attempts and deliveries have different identities.
- Restore working context from durable facts and source references.
- Persist budget reservations across retries and concurrent workers.
- Commit the result before acknowledging the delivery.
- Reconcile remote effects that a local transaction cannot cover.

## Workbook pointer

Exercises: Workbook 7, Chapter 7.
