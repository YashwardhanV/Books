# 7. Serving open models

## What you will build

Your adapter can write a card in a notebook. A reader wants twenty cards before class, while another reader wants one answer immediately. You will follow both requests through a model server, estimate GPU memory, measure a local endpoint and calculate cost per million tokens. Your Shelf v7 release plan will keep the hand-built agent beside the graph. You will also verify which model produced each flashcard.

## Java bridge

> Think of a servlet container with a request queue and a limited pool of workers. Increasing the queue can reduce rejected requests while increasing waiting time. A model server has another constraint. Active sequences retain memory as they grow, so two requests of equal age can occupy very different amounts of the device.

## Concepts

### The second reader arrives late

At 08:00 a student starts a batch of twenty practice cards. At 08:01 another reader asks a short question about a draft. The first job can wait a minute. The second reader is looking at an open screen.

A notebook often runs one generation, waits for completion and moves to the next. If the short question joins the end of that sequence, it may wait behind nineteen unrelated cards. The model's speed on one prompt tells you little about that experience.

**Serving** means operating a model behind an interface that accepts work, schedules computation and returns results. **Inference** is the computation that uses learned parameters to produce predictions. A serving system also handles loading, queues, memory, cancellation and errors.

A **request** can produce many generated tokens. It can also stop early, exceed its limit or lose its client. The server must decide when to admit new work and when to release resources held by old work.

For Shelf, the useful unit is an accepted card or a supported answer. Throughput in tokens per second helps explain performance. It does not tell you how many outputs a student can actually use.

### Two phases of generation

During **prefill**, the model processes the supplied prompt and prepares information needed for subsequent generation. A long chapter extract can require substantial work before the reader sees anything.

During **decode**, the model generates successive tokens. Each new token depends on earlier choices. The model can work on several independent sequences together, although it cannot know an individual sequence's next sampled token before producing the current one.

The **key-value cache**, often called the KV cache, retains attention keys and values for earlier positions. It saves repeated computation. It also occupies memory for each active sequence, subject to implementation details such as sharing and eviction.

A short prompt followed by a long answer spends much of its time decoding. A large prompt followed by a two-word answer may spend most of its time in prefill. The same total token count can describe very different work.

That is why Chapter 4's shorter prompt can affect more than cost. It can reduce the time before the first output and leave more memory for other requests. Test whether the omitted examples also reduce card quality.

### Static and continuous batches

A **batch** groups independent work so the hardware can process it together. In a simple static batch, several requests start together. New work waits until the batch is finished or the implementation explicitly makes room.

Imagine two available sequence slots. A needs two decode steps. B needs eight. C arrives just after the first step and needs three. Ignore prefill, padding costs and scheduling overhead for this small example.

With a fixed group, A finishes after step two. Its slot remains unavailable to C while B completes the eighth step. C then runs for three more steps. The last completion occurs at step eleven.

With **continuous batching**, the scheduler can reconsider the active group between iterations. When A finishes, C enters the free slot for steps three through five. B still finishes at step eight. The final completion now occurs at eight.

This example assumes the duration of a step stays constant. Real step times depend on batch composition, hardware and the amount of context. It demonstrates an opportunity for improvement. It makes no promise about a measured speedup.

A scheduler also has to decide how much prefill work can join ongoing decode work. A long prefill can delay readers who are already receiving tokens. **Chunked prefill** divides long input processing into smaller pieces that can be scheduled alongside other work.

A choice that maximises total throughput can make interactive responses feel uneven. Track the gap between successive visible tokens as well as total completion time. For a card delivered only after validation, the time to the complete usable result matters most.

### What vLLM contributes

vLLM is an inference and serving engine for supported models and hardware. Its scheduling and memory management allow many requests to share a model. It also exposes an HTTP interface compatible with common OpenAI-style client requests.

One important idea is **paged attention**. The engine manages cache storage in blocks. It maps logical token positions to physical blocks, so a sequence can occupy several separate regions.

Think about a sequence that might reach 2,000 tokens but ends at 150. Reserving its full maximum in advance can waste capacity. Allocating blocks as it grows reduces that waste. The final partially filled block still occupies space.

A **prefix cache** can reuse computation for eligible identical beginnings of requests. A shared system instruction or a repeated passage may benefit. Changing a token near the start can prevent reuse of later blocks. Actual reuse depends on the engine and configuration.

A benchmark that repeats one prompt many times can therefore look unlike a study session containing unrelated chapters. Measure repeated and varied prompts separately. Record whether the server was warm and whether prefix reuse was enabled.

An endpoint that accepts the same JSON fields can still differ in chat templates, stop rules, tool support and token accounting. Keep a small contract check for each engine. A successful connection establishes only the first part of compatibility.

**Checked: 15 December 2026.** See the [vLLM quickstart](https://docs.vllm.ai/en/stable/getting_started/quickstart/), [LoRA serving guide](https://docs.vllm.ai/en/stable/features/lora/) and [quantisation support table](https://docs.vllm.ai/en/stable/features/quantization/). Hardware support and installation requirements can change between releases.

### Estimate the weights first

Take an illustrative model with seven billion parameters. At two bytes per parameter, the raw weights occupy fourteen billion bytes. In binary units that is about 13.04 GiB. One GiB equals 1,073,741,824 bytes.

At one byte each, raw storage falls to about 6.52 GiB. At four bits each it falls to about 3.26 GiB. These figures exclude quantisation metadata, higher-precision components, runtime memory and the KV cache.

A device advertised in decimal gigabytes and a tool reporting binary gibibytes can appear to disagree. Convert all numbers to the same unit before deciding that memory is missing.

If the model barely fits before the first request, ordinary traffic can still fail. The runtime may allocate workspaces, capture execution graphs or reserve memory for future sequences. Leave room for those costs and measure them under load.

The smaller half-billion-parameter model from the notebook is a convenient starting point. The seven-billion example gives you round numbers for planning. Read the actual architecture configuration before applying any cache estimate to another model.

### Estimate one token of cache

For a conventional decoder with uniform attention layers, multiply five quantities. Start with two for keys and values. Multiply by layers, key-value heads, width per head and bytes per stored element.

A **head** is one attention component. Some architectures share key and value heads across several query heads. Using the larger query-head count in that case can greatly overstate cache memory.

Suppose a model has 32 layers, eight key-value heads, a width of 128 and two-byte cache elements. The product is 131,072 bytes per token. That is 128 KiB.

A sequence holding 2,048 tokens then needs 256 MiB for this idealised cache. Eight such active sequences require two GiB. If each grows to 4,096 tokens, the group reaches four GiB.

Add 13.04 GiB of raw weights and two GiB of cache. A hypothetical 16 GiB device has less than one GiB left for everything else. That is a warning to measure carefully or reduce the proposed workload.

| Item | Assumption | Estimate |
|---|---|---|
| Weights | 7B at 16 bits | 13.04 GiB |
| One token | 32 layers, 8 KV heads | 128 KiB |
| One sequence | 2,048 tokens | 256 MiB |
| Eight sequences | Equal lengths | 2 GiB |
| Combined | Before overhead | 15.04 GiB |

This estimate assumes full attention with all previous positions retained and no cache sharing. Sliding windows, compressed representations, mixed architectures and sharding can change it. A paged cache can introduce block rounding. Use the estimate to choose a starting experiment.

The token count includes prompt and generated positions currently retained. A request with a 1,900-token prompt and a 300-token output can grow beyond a 2,048-token budget. Decide how to handle oversize requests before they enter the queue.

### Quantised deployment is its own experiment

A training setup using QLoRA produced an adapter beside a particular base. A serving engine might load a prequantised checkpoint using a different representation. Applying the same adapter on that base can change the numerical behaviour.

**AWQ**, or activation-aware weight quantisation, is one family of weight quantisation approaches. A published AWQ checkpoint includes information about the representation expected by compatible inference software. A four-bit label alone does not specify a file format.

Check the model architecture, precision, device capability, installed engine and adapter compatibility together. Support for a quantised model and support for LoRA separately do not guarantee that their particular combination works.

You have several deployment choices. You can load an ordinary base with a separate adapter. You can merge a compatible adapter into suitable base weights and export a new checkpoint. You can then quantise a supported export if the tooling and permissions permit it.

A merge combines the learned update with the target weights. After merging, toggling the old adapter on top can apply its effect twice. Keep the unmodified base and record which export already contains the modification.

Quantising after a merge can reduce or distort some learned changes. Run the same held-out cases before and after conversion. Compare the tokenised prompts as well as final cards. Template changes can be mistaken for quantisation damage.

For the first deployment, separate your experiments. Serve the ordinary model, then the same model with a supported adapter. Test a prepared AWQ model independently. Combine them only after the separate checks make failures easy to diagnose.

## Build it

### Runs on your machine — establish a local contract

The companion contains a local client that reads its model name and endpoint from the environment. The default address points to Ollama on the same machine. The sample configuration uses an open model tag and requires no paid account.

Start with the small synthetic passage included in the client. A successful call prints the response text, elapsed time, available token counts and whether the result matches the Card schema. The final line reports total duration, failures and a latency percentile.

The content varies with the loaded model. A valid JSON object containing the wrong duration should still fail your factual check. The client's shape flag deliberately makes no claim about support.

The lab accepts only the two loopback endpoints used in the book. A **loopback address** reaches a service on the same machine. A notebook on a remote computer has its own loopback interface. It cannot reach a laptop's local server by using the same address.

Keep the experiment private to the machine. The example omits public deployment controls and uses synthetic text. A shared service needs separate access management, workload limits and operational review.

**Checked: 15 December 2026.** The [Ollama compatibility guide](https://docs.ollama.com/openai) describes the local chat interface. The companion uses a direct HTTP request and does not depend on a paid model client.

### Runs on your machine — serve the selected weights

Use the isolated serving instructions in the companion. They start a vLLM server on the local interface, set a small maximum context and select a model by name. The training environment and the serving environment can require different builds of PyTorch.

First confirm that the server lists the expected model identifier. Match the client configuration exactly. A local alias such as cards can represent a particular adapter, while the original model identifier selects the base.

Send one request to the base and preserve the returned text and usage. Restart with the intended base revision and the saved adapter enabled under a distinct alias. Confirm that the alias appears before sending a candidate request.

The client in the companion uses a training-style synthetic passage for connectivity. For evaluation, substitute independent permitted cases and keep their mapping to source records. An answer to a familiar example is a useful connection check and a weak quality test.

Check a known case where the adapter changed the development output. If the server returns the base answer for every input, inspect the requested model name, loaded revision, adapter path and serving logs. Similar output on one prompt proves little.

A prequantised checkpoint has a separate launch example. Stop the earlier server before reusing its port or memory. Confirm the supported quantisation method from the startup information. Record the first successful response and compare the same conditions and units.

When suitable hardware is unavailable, the Ollama route still lets you study the HTTP boundary and timing. It does not demonstrate that a particular vLLM GPU configuration works. Keep that part of the release evidence open until you can run it.

### Measure latency without hiding the queue

**Time to first token** is the elapsed time from a stated starting point until the first generated token becomes available. A client measurement can include network time and server queueing. A server computation metric may exclude both.

**Inter-token latency** describes the time between successive generated tokens. **End-to-end latency** covers the complete request. For a reviewed card, you may also measure time from submission until a validated preview appears.

The supplied client requests a complete response. It can measure end-to-end HTTP time. It cannot measure time to first token. A streaming experiment needs timestamps on actual content events. A header or empty role event should not count as the first generated text.

Report the median and a high percentile. The **95th percentile**, or p95, is a duration at or below which roughly 95 percent of observations fall. The example uses the nearest-rank method on successful requests and reports failures separately.

With twenty successful requests, sort the times and select the nineteenth. With only one, the percentile equals that single observation. A number printed to five decimal places can still describe very little evidence.

Timeouts deserve their own count. A server that fails on its slowest requests may show a better successful-request p95 while delivering a worse experience. Report completed requests, failed requests and the timeout policy together.

Measure throughput over wall-clock time. If eight overlapping requests each take two seconds and all finish within two seconds, the batch throughput is four requests per second. Adding their individual durations would count concurrent time repeatedly.

### Run a small load experiment

Warm the model with a separately recorded request. Measure one worker first. Repeat with two, then four, holding the token limits and workload constant. The lab bounds the number of local workers and requests to keep the exercise manageable.

The simple client repeats one input. This is useful for testing concurrency and exposes possible caching effects. A more representative workload contains different passages, lengths and answer types. Keep both reports and label each clearly.

A closed set of workers sends another request when a worker becomes available. This **closed-loop** design slows the arrival rate when the server slows down. It can hide queue growth under a fixed external arrival rate.

Imagine a student opens a deck and presses Generate twenty times at once. That burst creates a different arrival pattern. A service can perform well under steady workers and still give poor results during a burst.

Record the maximum number of queued requests and peak device memory when the engine exposes them. Watch for repeated preemption, where active work gives up resources and later needs to resume or recompute. The right response may be lower concurrency or shorter prompts.

If throughput rises by ten percent while p95 doubles, the extra capacity may be a poor choice for interactive traffic. A background queue could still use it during idle periods. Separating the interactive and batch budgets is often simpler than searching for one perfect setting.

### Give cost a denominator

The next program uses an invented hourly charge of 36 rupees. It represents two hours of provisioned capacity, 600,000 input tokens, 120,000 generated tokens and 1,500 accepted cards. These are arithmetic examples. Use your own device measurements for a real comparison.

The program reports three values from the same cost. Each answers a different question. A strict data contract requires positive output and accepted counts for this particular report.

**Chapter 7 · meter.py**

~~~python
from pydantic import BaseModel, ConfigDict, Field


class Run(BaseModel):
    model_config = ConfigDict(
        allow_inf_nan=False, strict=True
    )
    hours: float = Field(gt=0)
    hourly: float = Field(ge=0)
    inputs: int = Field(ge=0)
    outputs: int = Field(gt=0)
    accepted: int = Field(gt=0)


def fake() -> Run:
    return Run(
        hours=2.0,
        hourly=36.0,
        inputs=600000,
        outputs=120000,
        accepted=1500,
    )


def report(r: Run) -> None:
    cost = r.hours * r.hourly
    total = r.inputs + r.outputs
    blend = cost * 1e6 / total
    print(f"INR per million total {blend:.2f}")
    per_out = cost * 1e6 / r.outputs
    print(f"INR per million out {per_out:.2f}")
    print(
        f"INR per card {cost / r.accepted:.3f}"
    )


if __name__ == "__main__":
    report(fake())
~~~

**Expected output**

~~~text
INR per million total 100.00
INR per million out 600.00
INR per card 0.048
~~~

The total spend is 72 rupees. Divide by 720,000 processed tokens and multiply by one million. The blended cost is 100 rupees per million total tokens.

Use only the 120,000 generated tokens in the denominator and the same spend becomes 600 rupees per million output tokens. This figure allocates the cost of input processing to the generated output. Label it clearly when comparing providers.

Divide by 1,500 accepted cards and you obtain 0.048 rupees per card. This figure includes rejected generation attempts if their time falls inside the measured window. It still excludes human review unless you explicitly add it.

A run with zero accepted cards has no finite cost per accepted card. Report the spend and the failure count. Returning zero would make a complete failure look like a bargain. The strict example rejects that input so the caller can report it separately.

### Calculate the price of idle capacity

Suppose the same workload arrives over eight hours while the machine stays provisioned. At the fictional 36 rupees per hour, spend becomes 288 rupees. The task still produces 720,000 total tokens, so the blended cost rises to 400 rupees per million.

A short benchmark run can make a dedicated machine appear four times cheaper than the daily workload justifies. Include idle time, startup and any periods when a reserved machine waits for requests.

For hardware you already own, separate cash cost from an allocated cost estimate. Suppose a measured additional power draw averages 0.18 kilowatts for two hours. That is 0.36 kilowatt-hours. At a hypothetical eight rupees per kilowatt-hour, the incremental electricity cost is 2.88 rupees.

The purchase price, cooling, repairs and time spent operating the service are separate choices in the accounting model. A study project can report incremental electricity and a fuller estimate side by side. State what you excluded.

Avoid treating a free notebook as permanent hosting capacity. Availability can change and the session can end. Use it for the training exercise under its applicable terms. A local server you control is easier to observe across a repeatable study session.

### When a hosted endpoint is cheaper

Consider an invented hosted price of 80 rupees per million input tokens and 320 per million output tokens. For our original workload the input costs 48 rupees. The output costs 38.40. The combined bill is 86.40 rupees.

The two-hour dedicated example costs 72 rupees and wins under those assumptions. The eight-hour dedicated example costs 288 and loses. The workload is identical. The difference comes from how long you pay for capacity.

With the same mix and a fixed 72-rupee window, the hosted price per million blended tokens is 120 rupees. Dividing 72 by 120 gives 0.6 million tokens as the simple break-even volume for that window.

This calculation assumes the machine can process that volume inside the chosen window while meeting the latency target. If it needs another device halfway through, the cost changes in steps. Recalculate around those capacity boundaries.

A hosted provider might charge separately for cached input, minimum requests or additional features. Compare like with like using current terms when you evaluate a real offer. No paid account is needed for the book's calculation.

A lower token price may still buy inferior cards. Suppose one service costs 60 rupees for 600 accepted cards and another costs 80 for 1,000. The second costs 0.08 per accepted card against 0.10 for the first.

Also consider whether the material can leave your machine, how quickly you can update the adapter and what happens during an outage. A price estimate can rule out an impossible option. It cannot settle every operational requirement.

### Put the costs back into the graph

A graph run can include retrieval, one draft, one repair, a review pause and a final save. A six-hour review pause should not monopolise a GPU sequence. Persist the preview and release model resources before waiting for the reader.

Assign each generation attempt an identity and record its usage once. A graph replay that reads an existing response should not create another model charge. A new generation caused by an edited passage should receive a new attempt record.

Reconcile the application ledger with server measurements over a fixed window. A difference can reveal missing retries, unrecorded streaming cancellations or a separate workload sharing the device. Keep unknown token counts visible.

Store the base revision, adapter name, quantisation mode and prompt version with each review outcome. A later complaint that the question changed after a restart becomes much easier to investigate when the actual served model is identifiable.

Use the known-good generator as a fallback only under an explicit rule. Record that fallback in the result. Otherwise a failing adapter can appear to have excellent availability because a different system silently handled every request.

## What goes wrong

### The model loads but a longer request fails

Weight memory fit while the growing KV cache or runtime workspace did not. Check actual input lengths, output limits and concurrent sequences. Reduce the initial workload and measure peak memory again.

### The server responds with an unfamiliar format

A different chat template or generation configuration may be active. Compare the same message after rendering with the notebook tokenizer. Verify stop tokens, model alias and the actual loaded revision.

### Quantisation saves memory and loses a condition

The converted checkpoint changes a small but important distinction. Compare the base, adapted and converted versions on the same conditional examples. Preserve the supported version until the converted candidate passes.

### Throughput improves while readers wait longer

Larger batches or long prefills can delay interactive work. Inspect queue time and high-percentile latency. Give background generation a separate budget or reduce concurrency during interactive sessions.

### A dashboard reports impossibly cheap tokens

The calculation uses peak throughput while excluding idle time and failed attempts. Reconcile total provisioned spend with delivered usage for the same time window. Label input, output and accepted-card denominators.

## Interview corner

**Why can continuous batching improve throughput?**

It can admit a waiting sequence as another finishes. This reduces unused capacity when output lengths differ. The actual gain depends on memory, prefill work and scheduling overhead.

**How would you estimate whether a model fits?**

I estimate raw weights, cache bytes per active token and the expected number of live positions. I leave room for runtime overhead and verify the estimate with representative requests.

**When would you choose a hosted API over a dedicated GPU?**

When demand is intermittent and its measured cost per accepted result is lower, provided quality, data handling and latency meet the requirements. I include idle capacity in the comparison.

## Shelf step

### Close the loop on Shelf v7

Start with the hand-built agent and the LangGraph agent available behind the same internal request format. A configuration choice selects one live path. A comparison run can inspect the other path with external effects disabled.

The authorised retrieval result should include the source identity and revision. The card generator receives only the approved text it needs. The application attaches the source reference, validates the returned fields and checks that the draft meets the review policy.

A review pause stores the draft and its revision. A returning reader sees the exact content under review. Approval is checked against current permissions and the current source policy. A stable save identity protects the final write during recovery.

The evidence for this milestone has four parts. First, preserve the comparison showing when the graph helps and what remains simpler in Python. Second, record why prompting and retrieval alone were insufficient for the chosen training target.

Third, retain the matched evaluation of your small model against its frozen base on independent source groups. A failed comparison remains a useful result, but the syllabus's improvement requirement remains open. Keep the previous generator available.

Fourth, demonstrate the selected open model behind a live endpoint. Record the model identity, successful and failed requests, hardware, time window and cost per million tokens. Include the accepted-card cost so the number has a product meaning.

Re-run the Gate C evaluation from Part 8. The familiar voice question should still lead to V2, with the correct evidence and duration. A missing schedule should produce an evidence gap. A rejected draft should leave the deck unchanged.

Then reproduce the opening incident. Interrupt the response after a successful save and resume the operation. The reader should find one card, the ledger should show the attempts and the store should identify the original commitment.

This is where the three subjects of the book meet. The graph explains progress. The model produces a candidate. The service supplies the computation. The application remains responsible for what the reader can trust.

Part 10 takes that single-reader demonstration into a wider setting. Keep the decision records, failure cases, measurements and remaining limitations. They will help you explain the system to a new user, a teammate or an interviewer.

## Recap

- Separate prefill, decode, queue time and delivery of a usable result.
- Size the KV cache using the actual architecture and live token count.
- Verify the adapter, template and precision in the served model.
- Include idle time and declare the denominator of every cost.
- Close Shelf v7 with matched evaluations and a demonstrated recovery path.

## Workbook pointer

Exercises: Workbook 9, Chapter 7.
