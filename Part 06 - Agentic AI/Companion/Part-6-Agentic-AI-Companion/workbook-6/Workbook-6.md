# Workbook 6 · Agents by Hand

**Part 6 : Agentic AI**  
*36 exercises and two independent project briefs*

Use a copy of the chapter programs for experiments. Keep the original tests intact. Write your own implementations for both projects. Record evidence in the supplied CSV or a notebook. The book supplies worked demonstrations. This workbook deliberately leaves the solutions with you.

For each chapter, make a prediction before you run anything. Then save the smallest trace that confirms or disproves it. Finish by explaining one decision in your own words. A passing test is useful evidence only when you can say what it proves.

# Chapter 1 · How tool calling works

## 1.1 · Separate identity from order

Modify the two lookups so the first finishes last. Capture the order in which each operation completes and the order in which results enter history. Explain which identifier lets you connect a result to its intended topic. Submit a trace with two distinct IDs.

## 1.2 · Tighten a schema

Define how whitespace-only topics should behave. Keep the published description and application validation consistent. Test an empty string, spaces, one useful character, forty characters and forty-one characters. Include an extra field and a numeric string for the limit.

## 1.3 · Exercise the choice policy

Create a test matrix with an empty list, one accepted name, a different name and duplicate IDs. Run it against auto, required and the named function policy. Distinguish checks performed during batch acceptance from checks performed during dispatch.

## 1.4 · Compare two meanings of both

Use the same two returned lists to answer two questions. One reader wants every chapter that covers either topic. Another wants only chapters that cover both. Write assertions for the result sets. Include a case where the second lookup is unavailable and explain which conclusions remain justified.

# Chapter 2 · The agent loop by hand

## 2.1 · Count the final decision

Write a fake that requests two distinct reads before finishing. Predict the terminal states for allowances of zero through four. Capture the actual number of decisions and observations for each allowance. Explain the smallest allowance that produces a complete answer.

## 2.2 · Exercise a shared deadline

Introduce a controlled delay during a lookup and another during a decision. Make each individually fit the run allowance while the pair exceeds it. Demonstrate that the whole run respects a single deadline. Avoid tests that require exact elapsed milliseconds.

## 2.3 · Require evidence

Create a fake that returns a confident answer immediately. Add an acceptance rule for a source-required question. Show one rejected unsupported response and one accepted response with a verified chapter. Keep ordinary conversation possible under a separate task policy.

## 2.4 · Build a trace reader

Record an ID, step, event type and elapsed time for each transition. Give a classmate a trace with one missing completion event. Document which conclusions are possible and which require additional evidence. Avoid logging full private passages.

# Chapter 3 · Designing good tools

## 3.1 · Refactor a public contract

Start with a combined operation that searches, generates and saves. Draw the boundaries at which the reader may want to change their mind. Write public contracts for your preferred design and explain which internal steps remain hidden. Include one preview that has no lasting effect.

## 3.2 · Reproduce an uncertain outcome

Simulate losing a response after the ledger accepts a request. Retry the same intent with reordered JSON fields. Then change one meaningful value and repeat. Assert both the number of stored entries and the receipt returned to each caller.

## 3.3 · Compare two owners

Give two readers the same intent key and different requests. Demonstrate that neither receives the other’s receipt. Repeat with an invalid first request. Document whether validation failure consumes a key in your design.

## 3.4 · Rank a catalogue

Invent twelve study operations and ten representative questions. Mark the correct operation for each question before ranking. Compare menus containing two and four choices. Report how often the correct operation survives filtering and whether any unavailable operation appears.

# Chapter 4 · Workflows versus agents

## 4.1 · Extend the router

Support one extra comparison phrase without accepting empty topics or unsupported requests. Use examples with different letter case and surrounding spaces. Capture which inputs fall back to clarification. Keep the accepted grammar documented.

## 4.2 · Remove a redundant model call

Build a variant that attaches a trusted citation through application code. Compare its call count with the revision workflow for single and paired questions. Explain precisely which source property the new version can verify.

## 4.3 · Test incomplete comparisons

Make one worker slow and another fail. Define a complete-or-fail policy and a labelled partial-result policy. Capture the handling of unfinished work in each version. Include the number of operations that actually started.

## 4.4 · Defend an architecture

Choose a fixed path and a bounded adaptive path for the same ten questions. Define success before running them. Record latency, calls, dropped topics and accepted answers. Write a short decision explaining which cases justify a change in control flow.

# Chapter 5 · Recovery, planning and reflection

## 5.1 · Distinguish a miss from a timeout

Create a fake index with configurable outcomes. Demonstrate a valid empty response, a temporary timeout followed by success and two consecutive timeouts. Keep separate counts for planner decisions and actual read attempts. Explain why the resulting traces differ.

## 5.2 · Detect an alternating loop

Make a planner propose A, B, A, B. Then add a second page of A with fresh evidence. Build a detector that stops the unproductive cycle while permitting the new page. Document the exact values used for request identity.

## 5.3 · Preserve successful milestones

Prepare a two-source comparison where the first source remains valid and the second changes edition. Record the original plan, the observation that invalidates part of it and the replacement plan. Demonstrate that the first successful read is retained and the original budget still applies.

## 5.4 · Measure damage from a critic

Prepare ten supported drafts and ten with a known defect. Compare the first and revised responses against your labels. Count fixes, introduced problems, missed defects and unnecessary revisions. Separate measured token usage from illustrative estimates. State which criterion you would move into code.

# Chapter 6 · Agent memory

## 6.1 · Draw the lifetime of a fact

Classify a one-time request, an explicit saved preference, a completed chapter open and a quotation from a textbook. For each one, name the record owner, retention rule and retrieval purpose. Leave out information you cannot justify storing.

## 6.2 · Test the retention boundary

Use events aged zero, six, seven and eight days. Include a future-dated record and an out-of-order insertion. Compare your intended treatment with the demonstration. Show the difference between all eligible events and the two displayed events.

## 6.3 · Evaluate extraction

Create twelve short messages covering explicit preference changes, one-time instructions, negation and quotations. Label whether each should become a lasting preference. Measure false positives and missed preferences. Add a test that disables persistence even for an explicit request.

## 6.4 · Test forgetting during delayed work

Simulate a summary job that begins before a deletion and finishes afterwards. Design a version check that prevents it from restoring the deleted preference. Demonstrate that a different reader’s records survive. Write down which copies your deletion test actually covers.

# Chapter 7 · Multi-agent systems

## 7.1 · Preflight a batch

Extend the supervisor to reject duplicate, missing or mismatched assignments before starting a worker. Count worker calls with a spy, a test double that records invocations. Show that invalid batches start no work.

## 7.2 · Allow a useful return

Change the handoff example so a reader can return to the guide once with a new evidence reference. Block the same return when the evidence is unchanged. Retain an independent global transfer bound.

## 7.3 · Compare shared and isolated context

Give two workers a common question and separate excerpts. Repeat with the full combined material. Compare which constraints each worker preserves and count the input sent. Identify one fact that should remain with the final formatter.

## 7.4 · Estimate reliability

Choose four conditional success rates and compute the chance of full completion. Explain why four identical marginal rates would be insufficient if every worker depended on the same mistaken assignment. Propose one observation that could help you measure that dependency.

# Chapter 8 · Human in the loop and permissions

## 8.1 · Make the permissions table a test

Turn each of the twelve mode and operation combinations into an assertion. Add an unknown operation and a permission revoked after presentation. Check that every proposed export still requires review under all three modes.

## 8.2 · Tie approval to content

Create two versions of one preview with the same card count and a different answer. Demonstrate that a decision for version one cannot silently commit version two. Write the message shown to a reader whose tab displays the old preview.

## 8.3 · Trace competing decisions

Simulate an unrelated actor, an owner decline, a late approval and a repeated approval. Record the pending state and effect count after every request. Explain the difference between sequential replay and simultaneous requests handled by separate processes.

## 8.4 · Design the review surface

Sketch a phone-sized confirmation view with a destination, content preview, overwrite policy, expiry and clear choices. Add a route for inspecting the entire proposed content. Define what happens when the destination becomes occupied before the reader decides.

# Chapter 9 · Agent Engine from Scratch

## 9.1 · Check the four-row dataset

Calculate both metrics by hand for starting days one, two, three and four. Include limits of one and three. Compare each expected ranking with the program. Record a case where an unstable tie-break would change the output.

## 9.2 · Replace the decision maker

Write a new scripted model that requests sessions and finishes without keeping a copy. Reuse the original engine unchanged. Assert the final status, report body, memory update and absence of a pending proposal. Then deliberately request an unavailable operation.

## 9.3 · Explore negative paths

Submit a missing field, a repeated report, a request to keep before reading, an early finish and an expired approval. For each case, record the earliest decisive trace event. Show that the stored report count never exceeds the number of valid approvals.

## 9.4 · Compare the live and scripted paths

Runs on your machine. Use an installed local model with tool support if available. Compare three paraphrases of one reporting question. Record model version, chosen fields and stop status. If you are working offline, use three recorded response objects and label the results simulated.

# Project A · SQL Analyst Agent

Build your own version in a clean directory. Use the supplied program as a reference when reviewing your work. Keep synthetic data separate from personal study history.

## Scope

Support a bounded report over minutes and sessions. Add one meaningful extension, such as an optional inclusive last day. Describe how you will handle a reversed interval, an empty result and a top group tied with another group. Keep database operations inside a reviewed set of statements.

## Required evidence

- A data dictionary defines each row, unit, grouping and supported filter.
- A fixture has hand-calculated answers for ordinary, tied, filtered and empty results.
- A replayable model double exercises correction, clarification, repeated work and a successful answer.
- A trace distinguishes a report from an approved save and identifies the terminal status.
- A failure test confirms that an unsupported report field cannot reach the database handler.
- A short comparison explains when a form would serve a reader better than a model.

## Review

Demonstrate a successful report, an invalid first decision, a declined save and a replay. Score the result separately for numerical accuracy, control flow, approval integrity and reproducibility. Keep a failing case in your notes with the earliest event that explains it.

# Project B · Shelf v4

Start from your own Shelf v3 repository and its Gate B evaluation. Keep the old path available for comparison. Build the new controller yourself. Your existing user identity and retrieval scope must remain in effect throughout the run.

## Milestone 1 · Read with evidence

Provide search_books and open_chapter. Show a trace for one direct question and one two-source comparison. An answer must link to actual observed passages. Include an empty result, a missing edition and a stopped loop.

## Milestone 2 · Remember study activity

Separate temporary evidence from actual study events and saved preferences. Display the active records and support deletion. Demonstrate that a background retrieval is distinguishable from deliberate study. Run the same question with a second clean account.

## Milestone 3 · Review a write

Use make_flashcards to create a reviewable proposal. Keep the preview in memory. Verify that no file is written before explicit approval. Repeat after declining, expiring and changing a proposal. A repeated decision must not create an additional copy.

## Milestone 4 · Compare and explain

Replay your Book 5 cases through both paths. Add agent-specific cases and label them separately. Compare answer quality, citations, calls, timeouts, latencies and effects. Explain one case where a fixed workflow is sufficient and one where the next action depends on evidence.

## Exit review

Use the following checks without notes. Record a real demonstration for each one you complete.

- [ ] Write and explain the bounded loop with tools, deadlines and approvals.
- [ ] Defend a workflow or agent choice using paired evidence.
- [ ] Demonstrate working, episodic and semantic memory, including forgetting.
- [ ] Explain when a second agent helps and when coordination introduces errors.
- [ ] Show the reviewed content and receipt for one approved effect.
- [ ] Keep a README, reproducible test command and an honest list of limitations.

A checklist in this workbook records your own evidence. The reference programs alone do not establish that you built or deployed Shelf v4.
