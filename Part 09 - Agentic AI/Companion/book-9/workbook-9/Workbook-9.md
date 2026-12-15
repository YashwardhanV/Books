---
title: "Workbook 9"
subtitle: "Part 9 : Agentic AI · Frameworks, Fine-tuning and Serving"
lang: en
---

# How to work

Start with the offline examples in the companion README. Save your own work in a separate folder. Each chapter has four exercises. The two projects at the end connect them. The project briefs leave the implementation and solutions to you.

Use fictional passages until you have established which training, hosting and review uses are permitted for your sources. Keep raw private content out of public repositories. For each result, record the date, code revision and exact inputs.

**Evidence labels** help you distinguish what you can claim. Mark a paper calculation as *estimated*, a fake-client observation as *simulated*, a device measurement as *measured* and an incomplete check as *open*.

# Chapter 1 · What a framework buys you

## 1.1 Follow the second save

Read the supplied events.csv in timestamp order. Group events by operation, then by attempt. Identify which facts rule out a display-only duplicate. Propose a new sequence of events after your repair.

**Submit** a short incident note containing the first uncertain outcome, the first point where the problem became visible and one observation still missing.

## 1.2 Find the retry owner

Give a fake client its own two-attempt policy. Call it through the chapter router under repeated timeouts. Record every invocation and every underlying attempt. Now keep only one owner of retries.

**Check** that a malformed response consumes no extra transport attempt. Confirm that a second timeout leads to a documented terminal outcome.

## 1.3 Read an upgrade notice

Choose an installed dependency and find one release note affecting defaults, persistence or deprecation. Record your installed version, the target version and the affected symbol. Trace the symbol to the actual call site.

**Submit** a paragraph recommending an immediate change, a scheduled migration or no action. Include one test that could prove your interpretation wrong.

## 1.4 Leave the framework

Imagine that the graph dependency disappears next month. List the saved cards, waiting approvals, old traces and display events you would still need. Rank each by recovery difficulty.

**Check** that an ordinary saved card remains readable without executing its old workflow.

# Chapter 2 · LangGraph

## 2.1 Follow every branch

Run the review example with a passage, an empty passage, an explicit rejection and a string containing the word false. Use fresh thread identifiers. Record which updates arrive before each outcome.

**Submit** a table of initial input, pause count, resume value and final result. Explain how the caller knows whether a decision is pending.

## 2.2 Observe replay

Add a diagnostic counter before the interrupt in a private copy. Add another after it. Pause and resume once. Repeat with an independently created graph and saver.

**Check** which count changes on replay and whether the new saver can locate the interrupted execution. Keep all effects within the test process.

## 2.3 Change a source during review

Use two synthetic revisions of schedule V2. In revision A, the duration is 48 hours. In B, it is 31 hours. Approve the old preview after changing the active source.

**Submit** the message shown to the reader, the source revision stored with the preview and a test demonstrating that stale approval cannot commit.

## 2.4 Join two evidence branches

One search returns voice and V2. Another returns V2 and T2. Introduce a second copy of V2 with conflicting content. Define how you handle duplicates, order and conflicts.

**Check** that reversing branch completion order preserves the evidence decision. Document whether conflicts stop the run or require review.

# Chapter 3 · Lightweight options

## 3.1 Reproduce the comparison

Count the nonblank implementation lines in compare.py under the book's rule. Repeat after moving graph compilation and agent construction into shared setup. Report both measurements.

**Explain** whether your second count changes the maintenance work or simply moves code outside the measured region.

## 3.2 Observe invalid output

Return a card with an extra field, one with an empty answer and one with a convincing wrong duration. Use each implementation. Record where each failure becomes visible.

**Submit** a shared application error vocabulary and one test for a structurally valid but unsupported claim.

## 3.3 Test input propagation

Replace the fixed fake with a recording double. Send one voice question and one typed question. Check exactly what text arrives at each boundary. Where a library uses messages, inspect the user message separately from schema instructions.

**Check** that an implementation cannot pass simply by returning the same fixed answer for both inputs.

## 3.4 Defend a choice

Choose one implementation for a batch import, one for an approval service and one for a deterministic citation formatter. Write down the existing infrastructure each choice assumes.

**Submit** one decision record per workload. Include a condition that would change your recommendation and the cost of switching.

# Chapter 4 · When to fine-tune

## 4.1 Diagnose before training

Create three copies of the same failure. Remove the source in one, strip the heading in another and preserve perfect evidence in the third. Keep the question fixed.

**Submit** the exact packed input for each synthetic case, the earliest failed stage and the smallest credible repair.

## 4.2 Build an oracle comparison

Take twelve permitted cases spanning direct rules and exceptions. Run ordinary retrieval and reviewer-selected evidence with one frozen prompt. Label both outputs independently.

**Check** how many failures survive the ideal passage. Record missing-source, selection, packing and generation problems separately.

## 4.3 Look beyond the mean

Use paired.csv. Count the four paired outcomes, total acceptance rates and changes by source group. Compute a second result giving every group equal weight. Investigate any reversals.

**Submit** a release decision under a rule prohibiting new critical failures. Keep the rule fixed while calculating the results.

## 4.4 Calculate the review budget

Estimate how many minutes you need for first review, second review and disagreement resolution. Compare a monthly volume of 200 cards with 2,000. Use observed editing times or clearly labelled assumptions.

**Check** how your decision changes if the model needs another training run every three months.

# Chapter 5 · Supervised fine-tuning

## 5.1 Inspect the label boundary

Run adapter.py and identify the earliest label that contributes to next-token loss. In the notebook, decode the corresponding boundary of a real training row. Compare the token sequence with your expected assistant response.

**Submit** one redacted or synthetic example with prompt length, supervised length and final token. Explain what would happen after a second manual shift.

## 5.2 Make leakage visible

Copy cards.jsonl into a working directory. Introduce a duplicate key, a repeated passage with changed whitespace and a group crossing the split. Run the validator after each change. Then introduce a paraphrase.

**Check** which mistakes the program detects. Design a second inspection for the paraphrase and explain how you avoid treating independent facts as duplicates.

## 5.3 Run the adapter lab

**Runs on your machine.** Use the notebook with the supplied records first. Preserve the base commit, trainable count, four logged losses, peak memory and paired development outputs. Repeat with four-bit loading if supported.

**Submit** two separate records of the configurations. If either path is unavailable, document the blocker. Keep the small sample result separate from any quality claim.

## 5.4 Conduct a blinded review

Prepare a broader, independent test set using source groups appropriate to your claim. Freeze the candidate, generate its paired output and use the blind review tool. Record critical comparisons before opening the mapping.

**Check** that every requested case has two outcomes. Report wins, losses, uncertainty, group counts and examples of preserved and lost conditions.

# Chapter 6 · Beyond supervision

## 6.1 Reproduce the margin

Calculate the policy and reference gaps for chosen and rejected scores of minus eight and minus nine against a reference of minus three and minus five. Try beta values of 0.1 and 0.5.

**Submit** both losses and a short explanation of why the absolute response probability alone does not decide the preference change.

## 6.2 Build a difficult pair set

Write eight pairs from four independent sources. Include cases where the longer answer deserves to win, cases where brevity wins and cases of equal length. Keep both answers grammatical.

**Check** whether another reviewer can predict the winner from length alone. Keep ties outside the strict-pair training input. Run the optional DPO experiment using only approved training rows.

## 6.3 Review a teacher

**Runs on your machine.** Use a locally available teacher on training passages. Flag unsupported numbers, vague subjects and questions that reveal their own answers. Record minutes spent reviewing rejected proposals too.

**Submit** raw generation count, accepted count, time per accepted example and one synthetic reproduction of a teacher mistake. Compare with your own writing time.

## 6.4 Improve ranking

Run rank.py. Add cases where both candidates have the same mode, then cases with a missing mode. Measure the first relevant position before and after fitting. Keep the evaluation pairs separate.

**Explain** whether a learned feature or a deterministic filter better handles a mandatory eligibility rule. Identify a problem no re-ranker could repair.

# Chapter 7 · Serving open models

## 7.1 Estimate memory

Use 24 layers, four key-value heads, a head width of 128 and two-byte cache elements. Compare four and twelve active sequences of 1,536 tokens. Add a hypothetical three-billion-parameter base at 16 bits.

**Submit** the estimate in GiB, the assumptions you excluded and the first quantity you would measure after launch.

## 7.2 Schedule a burst

Two slots are available. Request A needs three steps and B needs nine. C arrives after step one and needs four steps. D arrives after step three and needs two. Keep arrival order among waiting jobs.

**Submit** completion times for fixed groups and continuous admission. Name one hardware effect that could change your predicted speedup.

## 7.3 Measure a local endpoint

**Runs on your machine.** Follow SERVING.md. Record a cold request separately. Compare at least two worker counts for the same workload. Repeat with varied passages if you have suitable local capacity.

**Check** p95, errors, wall time, token counts, shape failures and factual errors. Keep missing usage values separate. Explain why the sample client cannot report first-token latency.

## 7.4 Reconcile two bills

Use windows.csv to compute blended cost, output-only cost and accepted-card cost per row. Compare the combined period using total spend and total usage. Account for idle time once.

**Submit** a break-even estimate against an invented hosted tariff with separate input and output rates. State the volume at which your machine would miss its latency objective.

# Project A · One review across two implementations

Build a small review service in your own repository. Begin with the same entry contract for the hand-built and graph paths. Give the two paths identical synthetic evidence. Keep live writes disabled on the comparison path.

1. Preserve the voice and typed distinction. Support a missing reference, ambiguous request and rejected draft.
2. Pause a draft and restart the worker. Resume the original revision through persistent storage.
3. Change a source after review begins. Check that the earlier decision cannot authorise the new content.
4. Simulate a lost response after a successful test-store commit. Retry with the original operation identity.
5. Compare selected sources, answers, attempts, final state and committed identities. Explain any differences.

**Submission** includes a small diagram, two replayable traces, a regression suite and a one-page decision record. A passing project preserves the evidence contract, recovers the waiting draft and commits only one intended save.

# Project B · From reviewed extracts to a served card

Use permitted notes covering independent source families. Define the claim first. Select a split that can test it. Freeze a strong baseline and a release rule before opening the final comparison.

1. Prepare the inventory, examples and split manifest. Review extraction boundaries and likely duplicates.
2. Compare ordinary retrieval with ideal evidence. Describe the remaining generation problem.
3. Train an adapter and reload it. Use development groups to choose one candidate. Document every attempted configuration.
4. Generate final pairs and perform a blind review. Report disagreements, critical failures and source-level uncertainty.
5. Serve the candidate privately if suitable hardware is available. Verify that the requested alias identifies the adapter. Compare notebook and served outputs.
6. Measure a complete usage window. Report cost per million tokens and per accepted card. Keep hypothetical rates visibly labelled.

**Submission** includes a model record, a review report, a serving log and a release decision. A failed quality comparison is a valid experiment. Keep the improvement milestone open until fresh evidence supports it.

# Shelf v7 evidence sheet

Copy the provided release.md into your project notes. Link each claim to a specific artefact. Avoid publishing private source passages, raw checkpoint data or credentials.

- Gate C still passes on the revision under review.
- The hand-built and graph paths coexist and agree on required evidence.
- The framework choice and the choice to train are independently justified.
- A reloaded small model improves the declared task under the frozen rule.
- A live endpoint serves the intended model and reports a measured cost window.
- An approved draft saves once, rejection saves nothing and a stale review expires.
- The fallback is named, tested and visible in the trace.

Mark each item *demonstrated*, *failed* or *open*. Keep observations about the teaching programs separate from claims about your own Shelf deployment.
