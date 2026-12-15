# 3. Observability

## What you will build

A reader reports a slow answer with no citation. The request log says it succeeded. You will use OpenTelemetry to record a question, a planning call, a tool and a failed retrieval. Then you will follow the parent relationships to locate the broken step. You will also design four measurements that show how often this happens and how much work it costs.

## Java bridge

> Think of a servlet filter that assigns a request identifier. A logging context lets downstream code include that identifier. A trace adds the relationship between operations and their timing. When you submit work to an executor, the new thread needs the right context. The same concern appears when a Python task moves into a worker, a queue or another service.

## Concepts

### Start with a discrepancy

At 10:04, a student asks how long a voice checkpoint lasts. Shelf says it cannot open the schedule. The student tries again at 10:05 and receives the right duration. A chart of successful web requests shows two successes. The feedback queue contains one complaint.

Both records can be accurate. The server successfully delivered two responses. Only one contained a supported answer. A network status answers a transport question. Your reader cares about a task. A useful monitoring design makes both results available.

**Observability** is your ability to understand what happened inside a system using information it produces. A useful test is whether you can investigate a question you had never thought to ask. For example, do missing citations occur more often on voice requests that cross a worker boundary?

A **metric** aggregates measurements across operations. A **log** records an event with selected details. A **trace** connects the operations involved in one piece of work. Each helps you answer a different part of the student's complaint.

The metric tells you how many readers had trouble. The log may tell you which release handled the request. The trace shows whether the failure happened during planning, authorization, retrieval, verification or delivery. A single instrument rarely gives you all three answers.

### Decide what one request means

A spoken question can produce several partial transcripts before the recognizer settles on the final wording. Counting each partial transcript as a separate question inflates demand. Counting only completed answers hides cancellations and failures.

Choose a starting event. For the shared question handler, use acceptance of a finalized question. For the voice experience, also measure from the end of speech to first audible output. Keep both measurements. One helps the service developer and the other describes what a listener experiences.

Choose terminal outcomes that cover every accepted question. A useful set includes answered, clarified, insufficient evidence, degraded, denied, cancelled and failed. Assign one primary outcome per accepted question. Additional flags can describe retries or partial delivery.

A **degraded** response provides a reduced service because a dependency failed. The student who received a temporary notice experienced degradation. A reader asking about a genuinely absent schedule received insufficient evidence. The visible sentences may sound similar. The engineering response should differ.

Suppose 1,000 questions were accepted yesterday. Your final counts add to 973. Before celebrating a low error rate, locate the other 27. Some may still be running. Others may have vanished during a worker crash. An accounting gap is itself a useful signal.

### Give each operation a span

A **span** describes one timed operation with a name, an identity and optional attributes. An attribute is a named value attached to that operation. The outermost operation in a trace is called its root. A child span describes work performed within a parent operation.

For a small research request, the root is question. A planning span records the choice to look up a source. A tool span covers opening the record. Inside that tool, a retrieval span measures the actual lookup. A separate verification span could later check the answer.

Every span has a span identifier. Related spans share a trace identifier. The child records its parent's span identifier. These values let a viewer reconstruct the relationship even when events arrive in a different order.

Use stable operation names. A span called retrieve can represent thousands of related operations. A span named after an entire user question creates many unique names and may reveal private text. Put a small controlled category in an attribute when you need to distinguish task types.

Here is an illustrative timeline. Times are milliseconds after the question begins.

| Operation | Parent | Starts | Ends |
|---|---|---:|---:|
| Question | None | 0 | 420 |
| Plan | Question | 10 | 90 |
| Open | Question | 100 | 390 |
| Retrieve | Open | 120 | 370 |

The retrieval lasts 250 milliseconds. Its parent lasts 290 milliseconds. Together they account for 290 milliseconds on this part of the timeline. Adding them would count the same lookup twice.

The remaining 40 milliseconds inside open surrounds the retrieval. It may include a permission check, conversion or scheduling delay. A span tells you where time passed. You need further evidence before claiming which line of code consumed that time.

### Follow the longest dependency

Now imagine two reads beginning at 100 milliseconds. One ends at 240 and the other ends at 360. Verification needs both responses. It can start at 360. The combined elapsed interval is 260 milliseconds even though the two reads performed 400 milliseconds of work.

The **critical path** is the chain of dependent operations that determines completion time. Reducing the first read by 80 milliseconds changes neither the start of verification nor the final response time. Reducing the second by 80 can move verification forward by 80.

A slow operation may still matter when it sits outside the critical path. It may occupy a database connection that another request needs. Total work helps you understand capacity. Elapsed time helps you understand the experience of this reader.

Inspect gaps as well as named operations. A question taking two seconds with 200 milliseconds of visible work might spend most of its time waiting for a worker. Add enqueue and start events before tuning the language model.

### Carry context across boundaries

**Context propagation** means carrying the information needed to relate downstream work to its caller. Within a normal nested block, the tracing library can establish the active span. A queue or network call needs an agreed way to transmit relevant identifiers.

For a short synchronous request, the receiving service can continue the caller's trace using validated tracing metadata. For a durable job, you may want a fresh trace linked to the originating request. A link records a relationship even when ordinary parent and child timing would be misleading.

Consider a study guide generated overnight. The web request finishes after scheduling the job. The job begins four hours later. Treating the original request as open for four hours would make your web latency chart confusing. Use separate durations for acceptance, queue wait and job execution.

A trace identifier helps correlate events. It grants no permissions. Derive reader identity from your authentication system and validate access in the receiving service. Keep private account data out of tracing fields passed through systems with different audiences.

### Watch latency from the reader's seat

**Latency** measures elapsed time between specified events. Use a monotonic clock for local durations. A monotonic clock advances without jumping backwards when someone corrects the wall clock. Use calendar timestamps to line up events in reports.

For streamed text, measure time to the first useful content and time to completion. A loading message is useful feedback, yet counting it as the first answer can hide a slow model. Define exactly which event ends each timer.

Percentiles describe a distribution. Under the nearest-rank convention, the 95th percentile, or p95, selects the value at rank 95 among 100 sorted measurements. If 95 requests take 300 milliseconds and five take eight seconds, p95 is still 300 milliseconds.

That example explains why a single percentile can miss a painful group. Report the count above a reader-facing threshold as well. Five readers waited more than two seconds. A voice-specific chart might reveal that all five used the same interface.

Avoid averaging percentiles across servers. A worker serving ten requests and another serving ten thousand represent different populations. Combine compatible observations or histogram counts before computing a fleet percentile. A **histogram** groups observations into ranges and records how many fall in each range.

### Watch tokens and cost separately

A **token** is a unit of text or other input represented by a model's tokenizer. Record input and output counts separately for every model attempt. Include planning, verification and retries. A response with twelve displayed words can require several thousand input tokens.

When a server supplies usage figures, record their source and any relevant categories. When you estimate locally, label the estimate. An unavailable token count is unknown. Replacing it with zero makes a broken measurement look like a sudden efficiency gain.

Cost needs a unit and an accounting rule. A local model can have zero external API charges while consuming electricity and machine time. You can report processing seconds, token totals or a documented estimate in rupees. Keep measured quantities separate from estimated money.

Imagine a run with 600 input tokens and 40 output tokens for planning. Answer generation uses 1,200 input tokens and 80 output tokens. The run consumed 1,800 input tokens and 120 output tokens. Charging only the final call would omit 640 tokens of work.

If one attempt times out before usage arrives, keep the known subtotal and mark the run incomplete. Chapter 7 shows how reservations protect a spending limit even when the final measurement arrives late.

### Watch the right failures

An **error rate** divides a defined number of failures by a defined population. Suppose 100 questions create 130 tool attempts. Six attempts time out. Four recover and two questions end in failure. The attempt timeout rate is six divided by 130, about 4.6 percent.

The final failure rate is two divided by 100, or two percent. The two figures move differently when you add retries. Readers may get more answers while a dependency experiences additional load. Both rates belong in your investigation.

Correct denials deserve a separate count. If an unauthorized request gets rejected, the permission check worked. A sudden rise in denials could still indicate an account configuration problem. Track changes without treating every denial as an outage.

### Use structured logs sparingly

A **structured log** records named fields with defined meanings. An event might include time, release, operation, trace identifier, attempt number, outcome and duration. A query can then select degraded voice requests for a particular release without searching the wording of an exception.

An operational log rarely needs the whole question or source passage. Even an exception may include private arguments. Allow known fields, limit field lengths and classify errors into stable categories. Apply those rules before data reaches an exporter or a secondary log destination.

A **label** distinguishes groups within a metric. The number of distinct label combinations is called cardinality. Three interfaces and seven outcomes create at most 21 combinations before other labels. Adding a unique question identifier creates a new series for almost every request.

Use low-cardinality labels for metric groups. Put a permitted trace identifier in a protected log when you need to investigate one run. Place long-lived audit records under their own access rules. Each destination should receive only the information needed for its purpose.

## Build it

*Checked: 15 December 2026 · OpenTelemetry Python and Phoenix. See the source notes.*

### Record a real trace in memory

OpenTelemetry provides interfaces for recording telemetry, the measurements your application emits. A software development kit, usually shortened to SDK, implements those interfaces. A tracer starts spans. A processor handles completed spans. An exporter delivers those spans to a destination.

This listing uses a real Python SDK and an in-memory exporter. The model and retrieval results are controlled fixtures. A false value represents a simulated index outage. A legitimate empty search would need a different result in a real implementation.

Run `uv run python code/ch03/observe.py`. The returned rows deliberately omit variable identifiers and timestamps so the test can compare the output exactly.

```python
import json

from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from opentelemetry.sdk.trace.export.in_memory_span_exporter import (
    InMemorySpanExporter,
)
from opentelemetry.sdk.trace.sampling import ALWAYS_ON
from opentelemetry.trace import StatusCode


def fake_model() -> str:
    return "lookup"


def record(provider: TracerProvider, found: bool) -> str:
    tracer = provider.get_tracer("reader")
    span = tracer.start_as_current_span
    with span("question") as root:
        with span("model.plan") as model:
            model.set_attribute("decision", fake_model())
        with span("tool.open"):
            with span("retrieve") as read:
                read.set_attribute("matches", int(found))
                if not found:
                    read.set_status(StatusCode.ERROR, "index down")
        result = "answered" if found else "degraded"
        root.set_attribute("result", result)
        return result


def demo(found: bool) -> list[str]:
    provider = TracerProvider(sampler=ALWAYS_ON)
    sink = InMemorySpanExporter()
    provider.add_span_processor(SimpleSpanProcessor(sink))
    result = record(provider, found)
    rows = [f"result={result}"]
    for event in sink.get_finished_spans():
        rows.append(
            json.dumps(
                {
                    "step": event.name,
                    "status": event.status.status_code.name,
                }
            )
        )
    provider.shutdown()
    return rows


if __name__ == "__main__":
    print(*demo(False), sep="\n")
```

**Expected output**

```text
result=degraded
{"step": "model.plan", "status": "UNSET"}
{"step": "retrieve", "status": "ERROR"}
{"step": "tool.open", "status": "UNSET"}
{"step": "question", "status": "UNSET"}
```

### Interpret what ended first

The planning span finishes before the tool begins. Retrieval ends inside the tool, so it appears before its parent in the output. The root finishes last. This is completion order. Sorting by the order shown would reconstruct a misleading sequence of starts.

The retrieval has an explicit error. Its parent and the root show UNSET. That status means the code left their status unspecified. It says nothing about whether the student received the desired answer. The root's result attribute records degraded independently.

The program returns ordinary rows after the spans close. The test uses the actual stored span objects to verify the parent identifiers. This is stronger than checking whether four familiar words appear somewhere in the output. A disconnected retrieval span would fail the relationship test.

The example uses an always-on sampler. **Sampling** selects which traces to retain. During preparation, an environment setting caused the first version of this example to record no spans. The application still produced the expected degraded result. Explicit laboratory sampling made the demonstration reproducible.

For a busy service, recording every trace may be expensive. A decision made at the beginning can sample a small fraction cheaply. A decision made after observing completion can prioritize failed or slow requests. That second approach requires buffering enough information to make the decision.

Keep request counters independent of trace sampling. A collection that deliberately keeps most errors and few successes is useful for diagnosis. Its proportion of failures cannot estimate the overall error rate without appropriate sampling information.

### See the same spans in Phoenix

**Runs on your machine.** Phoenix is a self-hosted application that can display traces. The companion includes a local exporter using the OpenTelemetry Protocol, abbreviated OTLP. The protocol describes how telemetry moves between components. This example uses its HTTP transport.

Start a local Phoenix instance using the companion instructions. Keep the dashboard and collector on your own machine for this demonstration. The exporter sends synthetic spans to the local trace endpoint. It does not need your study library or a live model.

Run `uv run python code/ch03/phoenix.py`. The program reports degraded. In the viewer, locate the recent question span and expand tool.open. The retrieval should carry the index-down status. Confirm the root's result attribute and compare the nesting with the in-memory test.

A printed degraded result only confirms the application path. The exporter can fail independently. If the viewer stays empty, check the collector address, the protocol, the selected project and the time range. A successful application return cannot prove delivery to the collector.

The demonstration exports synchronously. In a long-running service, a batch processor can collect completed spans and export them together. Choose queue and shutdown limits. Losing a batch should be observable. A stalled dashboard must have a bounded impact on the reader's request.

### Investigate one complaint from start to finish

Return to the 10:04 complaint. Locate a permitted request reference in the feedback record. Resolve it to the corresponding trace through a restricted diagnostic view. Confirm that it belongs to the affected release and interface before expanding the operations.

The plan selected lookup. The authorized tool ran. The retrieval span reports an unavailable index. The root returned degraded. The next minute's trace uses the same plan and succeeds. These observations make a transient retrieval problem plausible.

They still leave several causes open. The index process may have restarted. A connection pool may have reached its limit. A deadline could have expired before the worker obtained a connection. Inspect the dependency metrics over the same interval and compare unaffected requests.

Suppose the pool showed twenty occupied connections out of twenty and rising wait time. Add a separate child operation for acquiring a connection. If that operation consumes the deadline while actual searches remain fast, scaling the model will have little effect.

A useful investigation ends with a testable statement. “Requests starting during the import waited for a connection and exceeded their retrieval deadline.” That statement suggests a controlled reproduction, a measurement to verify and a recovery rule for Chapter 4.

### Design the first dashboard

Put accepted questions and terminal outcomes above the other measurements. Show request count beside the latency distribution. Separate the spoken and typed interfaces. Display the fraction of requests with complete usage records beside cost and token totals.

Use release markers to show when a version changed. Compare similar periods of demand. A deployment just before a study group arrives can appear responsible for a traffic change. Look at question mix, cache state and dependency load before attributing the difference to code.

Give each alert an action. A rise in degraded requests with normal model latency should send you to retrieval and tool traces. A rise in missing token counts should send you to the usage adapter. A chart without a plausible next inspection is a weak alert.

### Check the cost of measurement itself

A developer runs a hundred synthetic questions with synchronous export. The median duration rises from 400 to 460 milliseconds. Before changing the model, repeat the same workload with an in-memory destination. Keep the same inputs, sampling choice and machine load.

If the in-memory run returns to 405 milliseconds, much of the difference may come from delivery. Repeat the comparison with batching. Measure memory use and dropped spans alongside latency. Moving work out of the request can move pressure into another queue.

The location of your timer matters here. A root span finishes before its own completed record is exported. The caller can still wait for synchronous processing after that timestamp. An outer client timer can reveal time that the root span omits.

That difference also helps when a user reports slowness despite healthy internal traces. The missing interval might be a connection wait, client rendering or speech playback. Compare measurements at both boundaries before declaring either observation wrong.

## What goes wrong

### Every operation appears as a separate trace

The library recorded spans, but none share the expected parent. Inspect the active context at task creation and worker entry. Carry approved tracing metadata across the boundary. Add an automated assertion for a representative parent relationship.

### The tracing system reports impossible totals

A dashboard sums nested durations and exceeds the elapsed time for every request. Calculate reader latency directly from the root timer. Use individual spans to explain overlap. Keep total processing work as a separately named measurement.

### A failing request has no trace

The request counter increased while the exporter received nothing. Check the sampler, process shutdown and exporter queue. Confirm that the application closes spans even on exceptions. Use complete sampling for a controlled synthetic reproduction.

### A log contains a private paragraph

An exception handler serialized the entire tool response. Replace broad serialization with an allowlist of diagnostic fields. Review affected destinations, restrict access and follow your incident process. Add a synthetic marker test that checks both span attributes and logs.

### The cost chart drops during an outage

Several requests lost their usage reports. The dashboard interpreted missing data as zero. Display accounting coverage, known costs and uncertain attempts separately. Reconcile late measurements before comparing the affected period with a normal day.

## Interview corner

**Why can a successful request contain an error span?**

A dependency can fail while the application returns a useful reduced response. I record the operation error and the reader-facing outcome separately. That preserves both the cause and the effect.

**Where would you put a question identifier?**

I would use an opaque identifier in a protected event or trace when correlation is justified. I would keep it out of metric labels because each unique value increases cardinality.

**How do you find the step worth optimizing?**

I inspect the critical path and any gaps between operations. Then I change one suspected bottleneck and compare end-to-end latency under similar demand. I check that quality and resource use remain acceptable.

## Shelf step

Start the shared question trace after accepting a finalized request. Add child spans around model calls, tool execution, retrieval and evidence checking. Record the actual route, attempt count and outcome using controlled values. Keep question text and private excerpts outside the operational trace.

Connect the voice turn and MCP entry points to this structure. A spoken request also needs timing for recognition and playback. Keep those measurements separate from the shared handler so the same library question can be compared across interfaces.

Preserve one synthetic failure trace with a short explanation of its first broken dependency. Record latency, token use, estimated cost and the relevant error counts for the same test session. These become the baseline for your recovery changes.

## Recap

- Count accepted questions and reconcile them with terminal outcomes.
- Use parent relationships to reconstruct an operation's context.
- Inspect elapsed time and overlapping work separately.
- Keep latency, cost, tokens and error rates tied to explicit units.
- Verify telemetry delivery independently of the application response.

## Workbook pointer

Exercises: Workbook 8, Chapter 3.
