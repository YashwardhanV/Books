# Workbook 3 · Calling Models Like an Engineer

Part 3 · Agentic AI with Python

Keep a short engineering notebook. For each investigation, write down the input, your prediction, the observed result and one change you would make. Start with a fixture. Move to a live local model only when the exercise calls for one. Use synthetic or personally authorised material.

The book explains individual techniques. This workbook leaves the implementations and decisions to you. The acceptance criteria tell you what evidence to collect.

## Chapter 1 · The raw API

1. Capture the request from raw.py inside a mock transport. Assert the method, path, content type, message order, model and stream setting. Introduce one deliberate route error and show which assertion catches it.
2. Produce four response fixtures. Include a normal answer, missing usage, an empty choices list and a length limit. Give each a distinct observed outcome. Make a missing count visible without converting it to zero.
3. Give a test reader and the local SDK reader the same question. Compare the input each receives. Document which metadata the string interface discards.

**Evidence to keep** — A redacted request shape, four outcomes and a provider capability table. Mark unsupported or untested features honestly.

## Chapter 2 · Streaming

1. Split a UTF-8 sentence containing ₹ between two bytes of the symbol. Compare decoding each chunk separately with using an incremental decoder. Then feed complete lines to the chapter parser.
2. Add a role-only event and an accounting-only event. Delete the terminal marker in a second fixture. Verify the difference between receiving the final word and acknowledging completion.
3. With a local model, record four times for three questions. Include the request start, first upstream text, first browser update and completion. Keep browser and server clocks separate. Stop a long answer manually.

**Evidence to keep** — One normal event trace, one interrupted trace, and the change in the interface after Stop. Show where each timer starts.

## Chapter 3 · Reliability

1. Replace random delays with a controlled sequence in a test. Simulate two temporary errors followed by success. Then simulate an invalid request, an excessive server delay and an exhausted attempt limit.
2. Run a save twice using one key. Repeat with changed content. Move the database to a temporary file and repeat after reopening it. Count rows and compare identifiers.
3. Admit two active operations at a time. Start five controlled operations. Cancel one waiting task and one active task. Verify a later request can acquire the released capacity.

**Evidence to keep** — A timeline of attempts and sleeps, an upper bound on total duration, and a row-count check after reopening the database.

## Chapter 4 · Cost and latency

1. Read the two fictional rate cards in fixtures/rates.csv. State the unit of every column. Reprice the traces in fixtures/attempts.csv under both cards. Keep unknown counts visible.
2. Create twenty response times with one extreme value. Report nearest-rank p50, p95 and maximum. Remove the slowest value, explain the selection bias and restore it.
3. Prepare a manifest for four independent chapter descriptions. Shuffle returned records. Include one duplicate ID and one missing ID in a second run.

**Evidence to keep** — One monthly scenario, a stressed scenario and a list of unresolved batch records. State whether each figure was measured or assumed.

## Chapter 5 · Anatomy of a prompt

1. Copy the policy to a new version. Change the rule for partial matches. Keep the demonstrations and the model fixed.
2. Write paired cases for a time slice and a waiting time. Include a question where a related number exists but the requested number does not.
3. Insert a technical passage containing closing tags, ampersands and literal braces. Verify that the passage stays separate from the question. Compare a prompt with no demonstrations against one with two.

**Evidence to keep** — A prompt diff, the rendered synthetic messages, correct matches, unsupported answers and unnecessary abstentions.

## Chapter 6 · Structured output

1. Feed the answer contract a blank answer, an unsupported category, a duplicate ID, a missing ID and a valid abstention. Identify the first failing check for each.
2. Return a valid label and ID with a deliberately false claim. Describe which check would require the source passage or a reviewer.
3. Extend the receipt contract for the discount in invoice.pdf. Choose one sign convention. Compare a correctly represented discount with a repeated discount and with a missing amount.

**Evidence to keep** — Tests covering structural, internal and source-level validation. Include one rejection after the correction budget is exhausted.

## Chapter 7 · Context engineering

1. Use the example window and then reduce it by 200 tokens. Predict the chosen sections before running your version. Keep a reason for every omission.
2. Construct an example where the greedy packer loses to a pair of cheaper passages. Then make those two passages duplicates. Decide whether the summed score still represents useful information.
3. Use fixtures/chapter.txt to create three orderings of the same target. Record approximate token offsets. Compare the model’s returned ID and its factual answer. Preserve the original section labels.

**Evidence to keep** — A budget ledger and a position comparison covering more than one target fact. Record the configured window and counting method.

## Chapter 8 · Multimodal input

1. Compare kite.pdf and scan.pdf. Extract text from each and render the first page of each. Decide which representation should carry the total and how to preserve the page reference.
2. Read chart.png. Explain what its baseline does to the apparent size of the difference. Report both an absolute and a relative change with units.
3. Take a photo of a printed synthetic receipt or use kite.png as the initial test. Compare the line reported by the local vision model against the original. Keep a manual review decision for unreadable digits.
4. Optionally record a short spoken definition containing a technical term and a number. Run the local transcription example. Check the term and number against the audio, preserving the time span of any correction.

**Evidence to keep** — A per-page routing decision, an image-backed extraction and one disagreement that reaches review.

## Chapter 9 · Testing prompts

1. Add five reviewed examples to a development copy of the suite. Include a legitimate question about a quoted command, a direct competing request, indirect noise, a missing fact and two similar section IDs.
2. Reserve another small set of new examples. Compare two prompt versions on the same inputs and record the case IDs gained and lost. Repeat the most variable cases.
3. Replace the live adapter with a stub that always gives one answer. Show the accidental successes. Then simulate a transport failure and distinguish an unfinished evaluation from a wrong answer.

**Evidence to keep** — A versioned case file, a comparison by ID, a reasoned decision about the revision and a rollback reference.

## Project A · LLM Cost Calculator

Build a Python command-line program that accepts arbitrary prompt text or a text file. Present a comparison for at least two named model configurations. Keep live calls optional and local.

### Inputs

- Accept the prompt, an assumed output length and daily volume. Allow the number of active days to be changed.
- Load per-million rates as decimal values with a currency, source date and model label. Start with the supplied fictional rates.
- Accept actual usage when available. Label token estimates with the counting method. Keep measured elapsed times distinct from forecasts.
- Import attempt traces. Preserve the link between question and attempt. A blank CSV field means unknown.

### Required behaviour

1. Reject negative counts, a cached subset larger than total input and invalid rates. Handle empty latency samples explicitly.
2. Display input, cached input, output, per-question estimate and monthly estimate. Include the effect of a changed cache assumption.
3. Report sample size, p50, p95, maximum, cancellation count, failure count and unknown usage. State which events enter each calculation.
4. Expose a monthly scenario with corrections and one without. Preserve the distinction between an actual local provider charge and a hypothetical hosted price.
5. Make the report reproducible from a saved configuration. Keep prompt contents out of the report by default.

### Acceptance review

Use the Chapter 4 example as a reference calculation. Add independent tests for zero usage, full cache membership, missing counts, small samples, multiple attempts and a rate change. A second person should be able to recreate the totals from your input files.

## Project B · Smart Data Extractor

Build a local extractor for receipts and invoices. Accept a PNG photograph, a digital PDF, a scanned PDF and plain text. The result must be a validated record or an explicit review outcome.

### Inputs and representation

- Start with the synthetic Kite files. Add an unfamiliar layout and a deliberately incomplete photograph. Use material you can process locally.
- Preserve a source identifier, page index, human-facing page label when available, and a crop or text reference.
- Decide how to handle an image-only page, a mixed page and a text layer that contradicts the picture.
- Define typed fields for document kind, vendor, currency, subtotal, adjustments, tax and total. Distinguish a missing value from zero.

### Required behaviour

1. Route each page to a suitable representation. Bound file size, page count and rendering work. Keep temporary material local.
2. Ask for evidence for important values. Validate shape and internal arithmetic. Compare the candidate to exact source lines when the text is reliable.
3. Handle discounts explicitly. Reject unsupported currencies or route them for review. Preserve the printed notation when normalising amounts.
4. Permit one bounded correction for recoverable model errors. Reject invented values, unresolved conflicts and incomplete streams.
5. Give a reviewer the original location, proposed value and reason for doubt. Do not silently save a guessed total.

### Acceptance review

Test a clean receipt, an invoice with a discount, an image-only scan, a missing currency, a swapped digit and a contradictory text layer. Include two wrong values that still balance. Report field-level outcomes and how many documents required review.

## Shelf v1 · Demonstration gate

Build this milestone in your own Shelf repository, extending the service from Part 1. Keep its existing book records. Each question uses exactly one selected chapter.

- [ ] The question and selected revision are recorded under one request ID. Only permitted sections enter the request.
- [ ] A local model produces a labelled stream. Draft, interruption, cancellation and validated completion are visibly distinct.
- [ ] The final object includes answer, confidence and sections_used. A valid abstention is distinct from a failed call.
- [ ] A citation opens the exact source revision. Unknown and duplicate references cannot reach the saved result.
- [ ] The request has an overall deadline, an attempt cap and a concurrency cap. An interrupted draft never merges with a different attempt.
- [ ] Stopping a local Ollama instance during generation leaves Shelf responsive. Restoring the instance allows a fresh question without restarting Shelf.
- [ ] A repeated save after a lost acknowledgement returns the same stored result. Reusing the operation key with a different payload causes a conflict.
- [ ] The report separates offline tests from live evaluations. It gives first-content time, total duration, known usage, failures and prompt revision.

Keep one normal trace, one unavailable-server trace, one mid-stream interruption and one save replay. Explain any remaining limitation before starting cross-book retrieval.
