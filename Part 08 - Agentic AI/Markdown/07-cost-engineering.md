# 7. Cost engineering

## What you will build

You will measure what one question consumes, decide when a small model deserves the first attempt and see how an exact cache changes the total. A four-question simulation will spend a fixed allowance. Then you will compare two routing policies under the same workload, design limits for concurrent readers and build a dashboard that reveals savings alongside quality.

## Java bridge

> Think of a connection pool with a limited number of permits. Two threads cannot safely read the available count and independently decide to take the same last permit. Token reservations have a similar concurrency problem. A transaction or atomic operation must make the decision and reserve capacity together. The eventual charge may be smaller than the reservation.

## Concepts

### Decide what you are trying to save

A local model has no per-request charge from a hosted provider. Your laptop still spends time and electricity. A long answer can make the next student wait. Repeated processing can reduce the number of questions you can serve before a study session ends.

Choose a quantity that corresponds to the problem. For a slow voice interface, first audible response may matter most. For a crowded machine, occupied processing time may dominate. For a fixed monthly allowance, estimated money and commitments matter. Token counts are useful in each case, with different limitations.

A **cost model** is a rule for translating measured work into a quantity you care about. Start by preserving the raw observations. You can change the cost rule later. Recovering missing raw counts from a single combined total is much harder.

The cost of one question includes more than the final answer. It can include classification, query rewriting, embedding generation, reranking, answer generation, verification and retries. A request that ultimately fails may have used almost as much compute as a successful one.

### Create a ledger for one question

A **ledger** is a record of charges and adjustments. Give every logical question an identity. Give every physical attempt a separate identity linked to that question. Record the selected model, input usage, output usage, elapsed time and whether the measurement is final.

Consider a comparison question with three model calls. Planning processes 300 input tokens and generates 20. Answering processes 1,500 and generates 170. Verification processes 600 and generates 35. The total is 2,400 input tokens and 225 output tokens.

If you record only the answer call, you miss 900 input tokens and 55 output tokens. That is 955 missing tokens out of 2,625. The omitted portion is about 36.4 percent. A dashboard can be precisely calculated and still describe an incomplete system.

A failed verification retry might introduce another 600 input tokens and 35 output tokens. Count it as a separate attempt. The reader still asked one question. The service now processed 3,260 tokens for that question.

Input and output tokens can have different processing characteristics. A long prompt may delay the first generated token. A long generated response keeps the model busy over many generation steps. Keep both counts even when a simple budget combines them.

### Convert measured work into an honest estimate

Suppose a controlled measurement finds that a computer draws an additional average 90 watts during a ten-minute batch. Power multiplied by time gives energy. Ninety watts is 0.09 kilowatts. Ten minutes is one sixth of an hour. The incremental energy is 0.015 kilowatt-hours.

Use a fictional electricity rate of ₹8 per kilowatt-hour. The estimated incremental electricity cost becomes ₹0.12 for the batch. If it completed 60 questions, the estimate is ₹0.002 per completed question. These are invented inputs for arithmetic, independent of any actual tariff.

State what the estimate leaves out. You excluded the machine's baseline draw, cooling, hardware wear and the cost of your time. You also assumed the measured power difference was caused by the workload. Other applications running during the sample could change the result.

A wall meter can give you a more direct energy reading. Measure a comparable idle period, repeat the workload and report a range. A laptop battery indicator is a rough instrument for a small batch. Choose precision that reflects the quality of the measurement.

If your priority is capacity, seconds of model occupancy per supported answer may be easier to interpret. You can report that value without inventing a currency conversion. Keep the accounting method visible beside the chart.

### Set a request budget

A **request budget** limits what one accepted task can consume. Set a maximum number of input tokens, generated tokens, model calls, retrieval operations and elapsed time. The tightest relevant limit determines whether another operation can begin.

For a short reading answer, imagine an allowance of 3,000 combined model tokens. Planning reserves 400. Retrieval supplies excerpts for the next prompt. The answer call needs room for its instructions, the question, those excerpts and a maximum response. Verification also needs an allowance.

A retrieved paragraph can be charged several times when copied into several calls. A thousand tokens of source material appearing in answering and verification may contribute two thousand input tokens. Budget based on the actual requests you intend to send.

Reserve enough capacity for a safe ending. If the remaining room cannot support another full research step, return the verified portion or ask a narrowing question. An agent that exhausts its budget before producing a useful response has wasted the reader's time.

Output caps can truncate a structured answer. A missing closing field may trigger a repair attempt that costs more than the shorter answer saved. Measure schema failures and repair calls whenever you lower output limits.

### Enforce reader and daily limits together

A per-question cap protects one operation. A reader can still submit many questions. A daily allowance bounds total demand over a defined period. A shared system may also need a global limit that leaves room for other readers.

Define the time boundary precisely. A calendar day in India begins at a different instant from a day defined in UTC. A rolling 24-hour window changes continuously. Both can be reasonable. Show the chosen reset rule in the user interface.

For illustration, give one reader 10,000 tokens per day and a maximum of 2,000 per question. The reader has spent 8,800. Two requests arrive at the same time. Each asks to reserve 900 tokens. Each individually fits the remaining 1,200.

A separate check followed by a later update allows both requests to proceed. Together they could reach 10,600. A single atomic reservation admits the first request and leaves 300 available. The other request must wait, shrink or receive a limit result.

Apply the same decision to all relevant balances. A reservation that succeeds against the reader's allowance and fails against the global allowance needs a consistent rollback. A database transaction can group those changes. An in-memory counter in each worker cannot enforce a shared limit by itself.

### Reserve, settle and reconcile

A **reservation** sets aside capacity before an operation starts. **Settlement** replaces the reservation with the observed charge. Reconciliation resolves uncertain or delayed charges. These three stages matter when a server reports final usage only after finishing a response.

Continue the example. The successful request reserves 900 tokens and actually uses 620. Release 280. The reader has now spent 9,420 and has 580 available. The second 900-token request still cannot fit. A smaller operation might.

If the client disconnects before the final count arrives, the model may continue generating. Immediately returning the whole reservation can let the reader exceed the intended cap. Keep an uncertain record and settle from authoritative information when available.

A reservation also needs a policy for abandoned work. A worker crash should never lock capacity forever. Give uncertain reservations a review path and an expiry process that accounts for possible completed work. Preserve the distinction between a confirmed zero charge and a missing charge.

Give settlement an idempotent identity. A duplicate completion notification must leave the final balance unchanged. Test the sequence where settlement succeeds, acknowledgement fails and the same message arrives again. The principle is the same one you used for bookmarks in Chapter 4.

### Cache an exact result

A **cache** saves a result for possible reuse. An exact answer cache looks for a matching key and returns the stored answer when the result is still valid. A successful lookup is a hit. A missing or unusable entry is a miss.

A useful key includes more than the visible question. Consider reader scope, collection revision, relevant conversation state, language, prompt revision, model or policy version and answer format. Include the inputs that can change either the content or the permission to receive it.

For our voice question, “How long?” depends on prior context. In one conversation the subject is voice. In another it is typed sessions. The same text should lead to different results. Resolve the subject before caching or include the relevant state in the key.

Be conservative with normalization. Trimming irrelevant whitespace may help. Lowercasing a case-sensitive identifier can change the requested record. Removing punctuation can change a mathematical question. Define normalization per task and test examples where a seemingly small difference matters.

A **time to live**, often shortened to TTL, limits how long an entry remains eligible. A short lifetime reduces some staleness. It cannot guarantee immediate revocation. Recheck current permission before returning private material and invalidate affected entries when underlying evidence changes.

### Understand semantic caching

A **semantic cache** looks for earlier questions with similar meaning. An embedding helps find nearby candidates. A second decision determines whether the earlier answer can actually serve the new question.

“How long does a voice checkpoint last?” and “When does my spoken checkpoint expire?” might share an answer. “How long did it last in the previous edition?” changes the time condition. “How long after I delete it?” changes the event. Similar words can hide important differences.

Treat similarity as a candidate search. Require equality for important structured fields such as subject, collection, requested date and permission scope. For sensitive or highly variable tasks, an exact cache or a fresh read may be the better choice.

Evaluate proposed hits against reviewed question pairs. Suppose a cache accepts 200 candidate matches and reviewers find six incorrect reuses. The observed false reuse proportion among accepted hits is three percent. The denominator is the accepted hits. It says little about the number of useful pairs the cache missed.

A threshold that increases hit rate can also increase wrong answers. Segment results by question type. A high-quality match on a fixed glossary may coexist with poor performance on dates and exceptions. Disable semantic reuse for categories where the evidence is weak.

### Distinguish prompt caching

**Prompt caching** reuses computation for repeated model input, often a common starting sequence. The model still generates an answer for the current request. This differs from returning a previously generated answer.

A stable instruction block and tool descriptions may form a repeated prefix. A changing question can follow that prefix. The serving system determines whether it can reuse prior computation and how it accounts for reused tokens. Support and reporting vary across runtimes.

Preserve the intended order and meaning of the prompt. Moving private conversation history into a shared prefix for efficiency can create an inappropriate boundary. Respect the serving system's isolation guarantees and avoid assuming that different readers share reusable state safely.

Compare the same workload with a cold and a warm runtime. A cold run begins without the relevant reusable state. A warm run begins after related work. Measure time to first token, full latency and reported reuse where available. Mark reuse unknown when the runtime supplies no evidence.

### Route easy work to a small model

**Model routing** chooses which model should handle a task. A small model may be sufficient for identifying a known subject or extracting a duration. A more capable model may help reconcile conflicting passages or explain a difficult comparison.

A small-first policy spends the small call on every cache miss. Some requests then require a larger call. The larger call can receive a fresh evidence package or a carefully checked intermediate result. Passing an unverified draft can carry the first model's mistake into the second attempt.

Define escalation using observable conditions. A missing required field, unsupported claim or unresolved comparison can justify another attempt. A model's own confident tone is a weak routing signal. If the evidence itself is absent, a larger model cannot restore it.

The two models must obey identical access and effect policies. A change in model capability should never widen the reader's permissions. A more capable model may also need more memory. Loading it can introduce delays that a simple token comparison misses.

### Calculate when escalation pays

Use an invented unit of processing work. One small attempt costs 100 units and one large attempt costs 300. Sending every miss directly to the large model costs 300 per miss. Small-first costs 100 plus 300 times the fraction that escalate.

At a 20 percent escalation rate, the expected work is 100 plus 60, or 160 units per miss. At 80 percent, it is 100 plus 240, or 340 units. The second workload would use less work by going directly to the large model.

The break-even point occurs when 100 plus 300 times the escalation fraction equals 300. Subtract 100 and divide by 300. The fraction is two thirds. Below that point the simplified small-first policy uses less work. Above it, the extra attempt is expensive.

This calculation assumes identical quality, fixed attempt costs and no switching overhead. Measure each assumption. An apparently cheap route that misses a required citation will need correction. An escalation that loads another model into limited memory may dominate the reader's waiting time.

## Build it

*Checked: 15 December 2026 · Python dataclasses and simulated unit charges. See the source notes.*

### Run a small accounting experiment

The following simulation starts with 900 token units. Each fake small call consumes exactly 100. Each large call consumes exactly 300. The fixed charges are artificial. A real system measures tokenizer counts separately. A cache hit avoids model work in this experiment.

The key includes a reader, revision and resolved question label. The data is fictional and immutable. The implementation is single-threaded and its meter represents one shared allowance for the run. The concurrency and settlement design above belongs in your own service.

Run `uv run python code/ch07/meter.py` from the book directory.

```python
from dataclasses import dataclass, field


@dataclass
class Meter:
    left: int = 900
    cache: dict[tuple[str, str, str], str] = field(
        default_factory=dict
    )


def fake_model(q: str, large: bool) -> str:
    if q == "duration":
        return "48 h"
    if q == "compare" and large:
        return "48 h versus 7 d"
    return ""


def ask(m: Meter, user: str, rev: str, q: str) -> tuple[str, int]:
    key = (user, rev, q)
    if key in m.cache:
        return m.cache[key], 0
    used = 0
    for large, units in ((False, 100), (True, 300)):
        if units > m.left:
            return "limit", used
        m.left -= units
        used += units
        answer = fake_model(q, large)
        if answer:
            m.cache[key] = answer
            return answer, used
    return "unknown", used


if __name__ == "__main__":
    meter = Meter()
    for query in ("duration", "compare", "duration", "other"):
        print(*ask(meter, "A", "r2", query))
    print("remaining", meter.left)
```

**Expected output**

```text
48 h 100
48 h versus 7 d 400
48 h 0
unknown 400
remaining 0
```

### Reconcile all four questions

The duration request misses the cache. The small model returns a supported fixture answer for 100 units. The meter has 800 left. The comparison also misses. Its small attempt returns an empty result, so the route spends another 300 on the large attempt.

The comparison consumes 400 units in total. The meter now has 400 remaining. The repeated duration question uses the same reader and revision. The cache supplies its answer with zero additional model units. The remaining balance stays at 400.

The final label is unknown to both models. Together they consume the remaining 400. The output says unknown. The meter stores no successful answer for that label. A failed question consumed as much as the successful comparison.

| Question | Small | Large | Left |
|---|---:|---:|---:|
| Duration | 100 | 0 | 800 |
| Compare | 100 | 300 | 400 |
| Duration again | 0 | 0 | 400 |
| Other | 100 | 300 | 0 |

The final attempt illustrates a design weakness. The fake router cannot distinguish insufficient model capability from a question outside the collection. A separate evidence check could end that last request earlier. Measure whether the check saves work without rejecting legitimate unfamiliar questions.

### Compare against the same baseline

Give a comparison system enough capacity to process the same four questions. A large-only policy without caching spends four times 300, or 1,200 units. It answers the first three and returns unknown for the fourth. The demonstrated system spends 900 units for those same fixture outcomes.

The difference is 300 units. Dividing by 1,200 gives a 25 percent reduction. That statement applies to this four-question fixture and this particular baseline. A 900-unit baseline budget would have prevented the fourth attempt. Report the uncapped comparison and the capped experience separately.

Now give the large-only policy the same exact cache. It needs three large attempts, also 900 units. On this workload the entire measured advantage over the original baseline can be achieved by caching alone. The routing policy adds no further saving here.

The arithmetic agrees with the earlier break-even point. Two of the three cache misses escalate, exactly two thirds. This is why changing two features together makes attribution difficult. Compare a baseline, caching alone, routing alone and the combination.

Without the cache, small-first spends 100, 400, 100 and 400. That totals 1,000 units for the same four questions when capacity permits. The cache saves 100 units on this route. Its saving depends on which model would otherwise answer the repeated question.

### Compare a larger workload

Consider an independent synthetic batch of 1,000 questions. An exact cache serves 300. Of the remaining 700, a small model completes 560 and escalates 140. Assume all routes meet the same quality requirements for this example.

A large-only uncached baseline consumes 300,000 units. Caching alone reduces that to 210,000. The combined policy uses 70,000 units for the small attempts and 42,000 for escalations. The total is 112,000 units.

The reduction from the initial baseline is 188,000 divided by 300,000, approximately 62.7 percent. The reduction from the cached large-only baseline is 98,000 divided by 210,000, approximately 46.7 percent. Naming the baseline changes how a reader interprets the claim.

Now suppose the combined route produces twenty unsupported answers that the baseline handled correctly. The arithmetic has stayed the same. The product decision has changed. The release gate must consider both work and quality, especially within the difficult cases that most need escalation.

### Read a dashboard before raising an alert

Start with accepted questions, supported answers and accounting coverage. Show total input and output tokens. Report the distribution of units per question and the total units per supported answer. Include work spent on failures in the numerator of that second figure.

For the four-question simulation, there are three supported responses and 900 units of total work. The cost per supported response is 300 units. The mean per submitted question is 225. Both are valid and answer different questions.

Display exact hits, semantic hits, candidate rejections, escalations and final failures. Keep the denominators visible. A 20 percent escalation rate among misses can correspond to a much smaller fraction of all questions when cache reuse is high.

An alert should describe a decision. For a fictional daily limit of 100,000 units, a warning might trigger at 70,000 committed units. A more urgent alert might trigger at 90,000. Count outstanding reservations when deciding whether there is room for additional work.

A projected daily total can help earlier. If a service spends 40,000 units in the first six hours, a constant-rate projection gives 160,000 for the day. A study service may be quiet overnight. Compare against a typical time-of-day pattern before treating the projection as a forecast.

Give the operator a bounded response. Pause optional batch work, reduce a permitted output cap or offer shorter answers. Maintain verification and access checks. Removing those stages to save units could turn a capacity issue into an accuracy or privacy incident.

## What goes wrong

### A cache answers the previous reader's question

The key contains only the input text. Inspect the resolved subject, reader scope, collection revision and permission check at delivery. Remove affected entries and test transitions between two synthetic readers before restoring reuse.

### Routing increases total work

Most difficult requests pay for both models. Calculate the escalation fraction by category and compare it with measured break-even costs. Route categories with predictable high escalation directly to the appropriate model when quality permits.

### One reader exceeds a daily cap

Two workers checked the same balance before either updated it. Replace separate reads and writes with an atomic reservation. Include outstanding commitments and use idempotent settlement so duplicate reports preserve the correct balance.

### The reported savings disappear on a cold machine

The demonstration started with loaded models and reusable prompt state. Report cold and warm conditions separately. Include loading time, memory pressure and the cost of switching models in your benchmark.

### Failed attempts look free

The usage adapter records only completed messages. Count all attempts, preserve known subtotals and report missing usage separately. Reconcile late records before using the ledger for budget decisions.

## Interview corner

**How would you prove that a cache saved work?**

I would replay the same authorized workload with a defined initial cache state. I would compare work, latency, support quality and wrong reuses. I would include the cache's own lookup and maintenance costs.

**When does a small-first route become expensive?**

It becomes expensive when the small attempt plus expected escalation work exceeds a direct large attempt. I estimate that point using measured costs and verify it by task category.

**Why reserve tokens before a request?**

Concurrent requests can otherwise spend the same remaining allowance. I reserve a bounded amount atomically, settle observed usage and preserve an explicit state for uncertain charges.

## Shelf step

Add a per-question ledger linked to the trace from Chapter 3. Record every model attempt, including failed verification. Mark measured, estimated and unknown quantities. Apply a per-request limit and a daily balance scoped to the authenticated reader.

Begin with an exact cache for a narrow class of stable questions. Preserve evidence revisions and recheck permissions before returning a hit. Introduce a second model only after you can compare its route against a cached baseline on the same cases.

Keep a report showing units per supported answer, total work, latency and your evaluation results before and after each change. Chapter 8 will use that report to decide whether a later quality improvement deserves its additional cost.

## Recap

- Record all physical attempts under one logical question.
- Reserve shared capacity atomically and settle measured work once.
- Distinguish exact answers, semantic matches and reusable prompt computation.
- Compare escalation costs with a direct route under equal conditions.
- Report savings with a named baseline and a quality check.

## Workbook pointer

Exercises: Workbook 8, Chapter 7.
