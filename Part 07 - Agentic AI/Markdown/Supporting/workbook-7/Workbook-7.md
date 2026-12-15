# Workbook 7 · Agents in the Real World

**Part 7 : Agentic AI**  
24 exercises · Two integration projects · Shelf v5 review

Use a separate copy of each chapter folder. Keep your starting example runnable. Open the project README for setup. Use public or invented material throughout. All solutions and your own Shelf integration are yours to write.

For each exercise, record your prediction before running anything. Save the result, the smallest explanation that fits the evidence and one remaining uncertainty. A correct refusal or a well-explained failure can be the best outcome.

## Chapter 1 · MCP fundamentals

### 1.1 · The silent connection

A client sends initialization at 40 ms. The response arrives at 170 ms. The server advertises resources only. The user asks for a search tool at 175 ms. The initialized notification leaves at 190 ms.

Draw the trace. Give the correct discovery decision at 175 ms and again at 195 ms. Extend the handshake fixture with both observations.

**Pass when** your test can distinguish waiting for readiness from a feature that the server never offered.

### 1.2 · Crossed replies

Add two connections named A and B. Each issues a request with ID 10. B replies first. A receives a duplicate response. A third request times out before its reply arrives.

**Deliver** a log with the connection, ID, owner and disposition. No reply may complete a different owner's request. Check that the map releases expired requests.

### 1.3 · Pick the appropriate primitive

A study app must list available editions, let the reader open an exact paragraph and offer a teacher's explanation template. Assign an MCP primitive to each. Explain one reasonable alternative for edition discovery. Describe the extra work when 400 editions require pagination.

**Pass when** the user can open a paragraph without paying for another generation and every discovery page is bounded.

## Chapter 2 · Build an MCP server and client

### 2.1 · Two public notes

Copy the catalogue and add a second invented resource about queues. Preserve the original one. Define how search handles a query that matches both. Run your client from a directory other than the server directory.

**Evidence** must include two successful lookups, a miss, whitespace, an overlong phrase and the URI opened for each successful result.

### 2.2 · A quotation that stopped matching

Change one word in the resource after taking a search result. Run the verifier. Then introduce separate edition identifiers and demonstrate what happens to a citation for the older edition.

**Pass when** a mismatch never appears as a verified quotation. Explain whether old evidence remains readable under your chosen retention policy.

### 2.3 · Two consumers of the same contract

Use the example client and another compatible host with the public fixture. If you work entirely offline, write a second small client that independently retrieves the resource and prompt. Compare the host's supported features with the server's advertised features.

**Deliver** a matrix for initialization, tools, resources, prompts and citation display. Mark any unsupported interface or unperformed check explicitly.

## Chapter 3 · Advanced MCP and other protocols

### 3.1 · An approval expires

Extend the review record to include a collection, a user and an expiration time. Keep a deterministic clock in tests. Change the collection after the approval and replay the request at the exact expiry.

**Pass when** only the unchanged, unexpired request can proceed. Record how a cancelled clarification differs from an expired permission.

### 3.2 · Nested inference

A top-level task permits 3,000 generated tokens. It has used 720. A server requests two summaries of up to 1,000 tokens each. Reserve 500 for the final answer. Decide which work can proceed and what a fallback would say. Repeat after one summary consumes fewer tokens than reserved.

**Deliver** a ledger that never spends the same allowance twice. Include a callback that arrives after cancellation.

### 3.3 · An integration proposal

Design a public citation comparison procedure using a skill folder, a catalogue tool and an optional remote specialist. Explain what data reaches each party. Sketch a legitimate remote authorization flow using synthetic names and no tokens.

**Pass when** the plan distinguishes procedure, data access and delegated work. Identify where audience, scope and resource ownership are enforced.

## Chapter 4 · Code-execution agents

### 4.1 · The denominator

Use the four supplied rows. Add a fifth row with an empty field, then a legitimate zero, in separate fixtures. Define totals, per-record averages and per-active-session averages. Specify what a missing value means.

**Deliver** expected values and a fixture that distinguishes sum from maximum. Keep the original row count visible.

### 4.2 · The proposal boundary

Use the source preview only. Test the two allowed expressions, an unknown column, an extra argument and an unsupported operation. Add malformed input and an empty CSV. Capture which stage rejects each case.

**Pass when** the rejected cases never reach the runner and accepted programs contain only the approved operation and validated integers.

### 4.3 · The runtime receipt

In a disposable lab environment, inspect the runner's settings and verify availability of its isolation controls. Use only the supplied integer fixture and a reviewed image. Compare the output with an independent calculation. Separately simulate a timeout with a fake runtime.

**Deliver** the image identity, requested limits, observed result and cleanup evidence. If you have no isolated runtime, complete the controller tests and mark the live run pending.

## Chapter 5 · Browser and computer-use agents

### 5.1 · A moving button

Wrap the form in two new containers and change the styling. Keep the visible labels. Then change only the button's accessible name. Compare which edits break the original locator.

**Pass when** you can identify the failing stage from the trace and repair the intended name without using screen coordinates.

### 5.2 · Yesterday's result

Start the page with the expected book already visible. Change the next request to return the wrong book after a delay. Show why a text-only check can pass early. Introduce a per-search result revision.

**Deliver** a failing test against the old behaviour and a passing test that associates the result with the current query.

### 5.3 · Five outcomes

Extend the offline fixture to represent an exact match, two editions, an explicit miss, service failure and a permission requirement. Keep the same user request. Design a different response for each terminal state.

**Pass when** a timeout never becomes a claim of absence and multiple editions never trigger an arbitrary first choice.

## Chapter 6 · Coding agents

### 6.1 · Find the missing regression

The included tests use the title AI and a valid page of one. Add a mixed-case title and a larger page. Create two harmless incorrect implementations in temporary copies to prove the new cases detect the intended defects.

**Deliver** test identities and before-and-after outcomes. Preserve the original tests unchanged.

### 6.2 · Caller compatibility

Write a miniature report consumer with three citations and one missing location. Compare rejecting the entire export with retaining valid citations and marking the missing one. Select a policy and justify the choice from the reader's perspective.

**Pass when** the consumer handles the expected validation failure and still surfaces unrelated programming errors.

### 6.3 · Review without running

An imagined formatting patch adds a dependency, copies full question text into diagnostics and changes test selection. Write a review identifying the new trust boundaries. Separate changes you can accept from changes that require evidence or removal.

**Deliver** a concise review with a concrete test request for each concern. No external repository is needed.

## Chapter 7 · Long-running agents

### 7.1 · Three interruption points

Extend the SQLite demonstration to interrupt before a commit, immediately after a commit and after the final result. Restart each case in a new process with the same persistent test database.

**Pass when** each job produces three ordered rows, duplicate attempts remain observable and a second job remains independent.

### 7.2 · Recover a delivery

With a dedicated local Redis instance, capture pending counts before delivery, after the simulated interruption and after acknowledgment. Extend the lab with one more entry. Verify that the claimant checks the job identity of each delivery.

**Deliver** a timeline linking the stream ID, job ID, worker and committed result count. Explain why the lab's zero idle threshold is inappropriate for live workers.

### 7.3 · Lost confirmation

A remote service may have created a study sheet before a timeout. Draw separate recovery decisions for a service with an idempotency key, one with an operation-status endpoint and one with neither.

**Pass when** each case explains what the worker knows, what remains uncertain and why another write is or is not justified.

## Chapter 8 · Voice agents

### 8.1 · A technical vocabulary set

Prepare six short questions featuring MCP, SQL, an edition number, a title, a correction and a pause. Use your own speech if audio is available. Preserve a reference transcript for each. Compare recognition of technical terms with recognition of less important words.

**Deliver** the reference, observed transcript, important-entity result and selected source. Mark simulated transcripts explicitly.

### 8.2 · A measured timeline

Record at least ten turns for an initial timing experiment. Include a cold launch. Keep first audio and end of playback separate. Identify timestamps you cannot directly measure. Avoid treating the short experiment as a reliable population percentile.

**Pass when** your timeline accounts for overlapping stages without adding their full durations twice. Name one optimization and the accuracy metric it might affect.

### 8.3 · A late answer

Simulate turn 12 receiving a late source card and a late audio chunk after turn 13 begins. Then simulate interruption during playback. Test cancellation separately from stale-result suppression.

**Deliver** an event log that identifies which chunks can reach the player, when the display changes and which action stops existing playback.

## Project A · A catalogue that can prove its citations

Build a standalone catalogue over three public notes in two editions. Expose search, resource reading and one prompt. Connect two consumers. Give one consumer deliberately limited features. Use the official SDK from the locked environment.

1. Write the input, output, miss and permission contracts before implementation.
2. Keep document revision and quote location with each hit.
3. Perform a read through a second consumer and compare the exact excerpt.
4. Demonstrate denied access, a changed tool definition and a stale source.
5. Save a short trace containing only safe identifiers and outcomes.

**Required evidence** includes a clean start, an ordinary lookup, a controlled failure, one rejected definition change and the tests that protect these cases. Explain any limitations imposed by the second consumer.

## Project B · A study session that survives an interruption

Combine a durable three-note job with a spoken status request. The job creates outputs independently of the voice session. Closing the voice session must leave the job under a defined policy.

1. Give the job a stable identity, an immutable input list and a shared budget.
2. Stop a worker after one commit and finish with a replacement.
3. Query progress through text and voice. Compare both answers with committed rows.
4. Interrupt the spoken answer and request a different note.
5. Verify that the new source and speech belong to the same active turn.

**Required evidence** includes before-and-after persisted rows, a redelivery trace, a timing timeline and a cancellation test. Separate the properties of your simulated tests from the live checks you completed.

## Shelf v5 · Personal build review

Use your own v4 codebase for this milestone. Keep the workbook projects and private Shelf data separate. Record an actual observation alongside each claim.

| Claim | Evidence to retain |
|:--|:--|
| A client can discover Shelf | Negotiated revision and capabilities |
| A second client can read a cited note | Matching URI, edition and text |
| Private material stays scoped | Denied read without a leaked excerpt |
| A spoken question reaches Shelf | Confirmed transcript and source |
| An interruption drops old answers | Ordered turn and playback events |
| A worker can resume | Durable output before and after restart |
| Limits survive retries | Attempt and remaining budget records |

Finish with a short demonstration of a successful answer, a refusal, an interruption and recovery. Keep any unverified environment-dependent check open. Part 8 will use these observations to build stronger production evaluations.
