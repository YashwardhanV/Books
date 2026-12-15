---
title: "Workbook 8 · Production Agents"
subtitle: "Part 8 : Agentic AI"
lang: en
---

# Your working agreement

Use a throwaway collection of fictional study cards. Keep all effects local. Use the fake client until your tests can distinguish a valid response from a fluent mistake. The two project briefs share a fixture so your second project can grade your first.

Read the chapter before opening its section. Write your prediction before running a program. Keep the input, observed result and one decision in a short work log. The examples in the book are worked demonstrations. The exercises and projects below are yours to implement.

The data folder holds a paper library in JSON, evaluation scenarios in JSON Lines and a four-row accounting worksheet in CSV. Each line of a JSON Lines file is a complete JSON object. Dates and rules are fictional. No external account is required for local work.

# Chapter 1 · Agentic RAG and research agents

**1. Where did the answer come from?** Open the cards file and draw the two chains of evidence. Underline the field that establishes which rule governs each question. Delete the applicable destination in a copy. Record what the assistant can still honestly claim.

**2. A correction changes the subject.** Use a conversation that starts with voice, switches to text and then asks which lasts longer. List the facts you may retain across each turn. Record the current subject separately from the earlier answer. Include a case where the reader begins with “How long?”

**3. A new edition arrives.** Write a second fixture where the approved voice duration changes and the former schedule remains available for historical questions. Decide how your assistant selects a revision. Demonstrate one current request, one historical request and one conflicting record.

**Evidence to keep.** Save the final answer, applicable revision, source chain, number of reads and stopping reason for each scenario.

## Project A · Research Assistant Agent

Build a local command-line reader that answers questions from the fictional card collection. It must be usable with a deterministic planner. A live Ollama planner is an optional second adapter. Never send private study material to an external service.

### Milestone A1 · Define the contract

Define a request with question, permitted collection, revision and conversation identity. Define a result with outcome, supported claims, evidence identifiers, observed operations and stop reason. Separate the trusted reader context from model-supplied data.

Decide which requests require no retrieval. Declare the maximum steps, elapsed time and evidence size. Record how you handle an expired request. Your planner may offer a small set of routes. Your code must enforce what each route can do.

### Milestone A2 · Resolve evidence

Support voice and typed sessions, a two-part comparison and an ambiguous request. Use a reference discovered from the first read for the next read. Confirm that draft records cannot silently replace approved ones. Keep the exact source for each claim.

Add one fixture with a missing link and another with a cycle. State whether an unresolved branch allows a partial answer. Keep the terms of your comparison explicit when converting units.

### Milestone A3 · Check the answer

Give the verifier a proposed answer, the question and the permitted evidence. Require support for the subject and duration. If the answer adds an unsupported exception, narrow or withhold it. Keep the viewer's source key separate from display text.

### Milestone A4 · Demonstrate the interface

Run the first six cases in the shared scenarios file and at least two new cases of your own. Save a short transcript containing synthetic material only. Include a greeting with zero reads and a completed chain with two distinct references.

**Acceptance criteria.** A changed approved duration changes the answer. A missing destination never borrows the other schedule. An ambiguous first turn prompts clarification. A cycle stops within budget. A correction updates the subject. Every displayed citation opens the permitted revision.

**Deliverables.** Keep the program, data contracts, fixture versions, tests, a sample session and a paragraph explaining a limitation. Save your baseline before beginning Project B.

# Chapter 2 · Agent evals

**4. Separate the three scores.** On paper, score a reversed path, a duplicate open, a missing citation and a correct cached response. Choose a separate rule for the warm cache. Explain the denominator for every fraction, including a zero-call case.

**5. Build a simulated reader.** Design a three-turn conversation with an ambiguous start and a corrected subject. Make the next message depend on the previous response. Keep the grading information outside those messages. Stop after a fixed number of turns and preserve the first failure.

**6. Find a hidden regression.** Invent two releases with the same overall pass count and different failures. Write their paired change table. Mark one mandatory case. Defend a release decision using the changed cases.

**Evidence to keep.** Save one outcome failure, one trajectory failure and one valid alternative route that passes your rules.

## Project B · Agent Test Bench

Build an evaluation runner that accepts an adapter for any agent able to expose the agreed observations. Begin with Project A and a scripted fixture agent. Your scorer should remain reusable when the underlying framework changes.

### Milestone B1 · Normalize a run

Accept an adapter that starts fresh state, accepts a turn and returns a final record. Separate proposed calls, authorized calls, physical attempts and verified effects when available. Declare missing observations as unavailable. A required missing observation makes a case inconclusive or failing under your published rule.

Create a versioned case file with identifiers, fixture names, starting conditions, visible messages and private expectations. Include at least one no-call case and one multi-turn correction. Keep expected results away from the agent input.

### Milestone B2 · Score and explain

Report outcome success, evidence coverage, call precision and recall, required ordering, efficiency and forbidden effects. Handle zero denominators explicitly. Allow equivalent independent read orders. Give the reviewer a short reason for each failure.

Report category counts and paired changes from a baseline. The default report should contain no raw private prompts. Keep a machine-readable summary and a brief human-readable table.

### Milestone B3 · Test the tester

Use a prepared candidate that returns the right duration with one extra open. Another candidate should use the right operations in the wrong order. A third should omit a citation. Confirm that the report attributes the failures to different properties.

Also run an empty selection. Your release command must fail if mandatory cases are missing. Include one deliberately improved candidate and show that it can pass. Save the process exit status alongside the report.

### Milestone B4 · Connect the gate

Adapt the example workflow for your own repository layout. Run the evaluation command on a proposed change. Keep a failing run for an intentional fixture regression and a passing run for its repair. Check the relevant branch rule. Use fake data and a deterministic model for this job.

**Acceptance criteria.** The same scorer evaluates two adapters without importing either implementation into scoring rules. It detects an invalid path even when the answer is right. It reports empty groups, limits the simulated conversation and returns a failing exit status for a blocked release.

**Deliverables.** Keep the adapter contract, runner, reviewed cases, two example reports, local command, workflow and links to your own runs. Record what the offline suite cannot prove about a live model.

# Chapter 3 · Observability

**7. Reconstruct the tree.** List each span's identity, parent, status and result for one synthetic failure. Identify which operation ended first. Explain why an ordinary transport response could still give the reader a degraded result.

**8. Find the critical path.** Start two independent reads at 50 milliseconds. They finish at 190 and 330. Verification then takes 80. Compare the effect of reducing each read separately by 60. Record total work as well as elapsed time.

**9. Design a dashboard.** Specify a unit, start event, end event, denominator and missing-data policy for each headline measurement. Include a request whose last model call has no usage data. Optional local work can export the synthetic trace to Phoenix.

**Evidence to keep.** Save the trace tree, your timing calculation and a dashboard sketch. Remove all unnecessary payloads before saving a diagnostic example.

# Chapter 4 · Failure engineering

**10. Spend the deadline.** Change the first attempt cap and retry delay in a copy of the simulation. Predict the last possible successful second attempt. Test one millisecond on either side and record the observed result.

**11. Recover an uncertain write.** Draw a timeline for a fictional bookmark that commits before its acknowledgement is lost. Define the idempotency identity and the behaviour for identical retries and changed arguments. Use only an isolated local store.

**12. Write an incident review.** Simulate a pool shared by imports and interactive reads using a few synthetic events. Explain the user impact, first broken contract and contributing conditions. Give two owners a measurable repair and a follow-up date.

**Evidence to keep.** Save an incident note and a regression that distinguishes unavailable retrieval from an honest empty result.

# Chapter 5 · The threat model

**13. Follow one private annotation.** List all stores and processes that receive it or a derived value. Include the displayed citation, any waiting audio, trace, cache and feedback record. Mark which component establishes the reader's identity.

**14. Build a register.** Use the ten risk names from the chapter. For each, name a plausible consequence, existing control, evidence and remaining uncertainty. Where an operation is absent, record how you verified that absence.

**15. Review a proposed feature.** A product request adds a button to share a public source. Describe what new data would cross a boundary. Decide which component may choose a destination. Explain how your design preserves a private reading path.

**Evidence to keep.** Save the register and a short decision about the highest-priority risk. Use only invented identifiers.

# Chapter 6 · Defences

**16. Prove least privilege.** Write a permission matrix for the reader, importer, feedback writer and reviewer. Describe one permitted operation and one denied operation per role. Check your own local test fixtures for both results.

**17. Inspect a quote.** Use a short synthetic title containing mathematical symbols. Compare what should appear in a plain text viewer and an HTML text context. Verify the effect of a missing key, an unexpected field and an oversized excerpt.

**18. Verify all destinations.** Give two synthetic readers distinct harmless markers. Inspect permitted model inputs, local responses, source cards and in-memory event records. Repeat with a warm cache and after a simulated permission change. Record any destination you cannot observe.

**Evidence to keep.** Save a report with permitted reads, rejected proposals, actual effects and missing observations. No real private data or external destinations belong in these checks.

# Chapter 7 · Cost engineering

**19. Complete the ledger.** Fill the empty columns in the CSV for four policies. Give each policy enough initial capacity for a fair comparison. Repeat under a 900-unit cap and distinguish completed work from demand that was refused.

**20. Compete for the last allowance.** Start two fictional 900-unit reservations with 1,200 units available. Describe the required atomic decision. Test settlement, a repeated settlement message and an uncertain result after cancellation.

**21. Check semantic reuse.** Create six similar question pairs. Vary the subject, time, revision, access and conversation context. Decide which pairs may safely share an answer. Record accepted matches and incorrect reuses separately.

**Evidence to keep.** Save the completed ledger, a named baseline, a comparison of supported outcomes and one example where a cheaper route fails a quality rule.

# Chapter 8 · The data flywheel

**22. Reconcile intake.** Create five synthetic negative ratings including one repeated delivery and one withheld topic. Count delivery attempts, unique events and pending candidates. Explain what changes if the reader later withdraws optional material.

**23. Review a report.** Choose an invented failure from Project A. Write a minimal reproduction with a source revision and a reviewed expected outcome. Reproduce it on the baseline. Add a nearby case that prevents a memorized answer from passing.

**24. Make the release decision.** Run both adapters on a fixed core and a separate set of recently reviewed examples. Show the paired transitions. Record any change in cost per supported answer and any newly broken mandatory case. Write your release or rollback decision.

**Evidence to keep.** Save a disposition for each candidate, the synthetic regression, the two reports and your reasoned decision.

# Shelf v6 · Gate C record

Copy this section into your own project log. Complete it only with observations from your own service. The companion's local tests are practice evidence.

- Shelf commit, collection revision, scorer version and model identity
- Successful GitHub Actions run for that commit
- Failing run for a deliberately introduced regression and evidence of the required check
- One trace showing the first failed operation and its reader-facing outcome
- Defensive case totals, permitted controls, observed effects and remaining uncertainties
- Cost per question with complete and incomplete usage counts
- One submitted negative event linked to a review and synthetic regression
- Baseline failure and repaired result on the same case
- Any unresolved issue, owner, next review and rollback condition

The series gate requires your own successful CI evaluation and a working feedback-to-evaluation loop. Keep the supporting evidence with your v6 release before moving to Part 9.
