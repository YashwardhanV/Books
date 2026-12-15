# How to use Workbook 5

This workbook accompanies *Part 5 : Agentic AI — Evals and Shipping*. You will build your own Shelf v3 in a separate repository. Keep this workbook as a record of your decisions, failures and evidence.

The three exercises in each chapter ask for an artefact you can inspect. A chapter is ready for review when you can reproduce each observation and explain the result without reading the worked example.

## Start with private working copies

Use the locked laboratory project in the companion. Keep unredacted data, credentials, private books and real feedback out of public repositories. The examples assume permission to use your own study collection. Use invented documents for a public demonstration.

The two case files contain the same fifty draft records in different formats. Choose either CSV for a spreadsheet or JSON Lines for code. Each question refers to *Part 4 : Agentic AI*. A plus sign in the chapter field indicates multiple chapters. The six negative cases carry a dash.

A review note is a proposed reference idea. Inspect the relevant text before accepting it. Preserve the original case ID if you correct a label and add a dataset revision. Assign new IDs to replacement questions. Record your edition and passage groups in your own private copy.

Keep your evaluation material outside the document ingestion directory. Never send a reference note to the model that is being evaluated. The development and audit sets should remain separate.

# Chapter 1 · Eval foundations

## 1. Document the decision

Choose one upcoming change to your Shelf v2. Write a five-line release proposal naming the user, the behaviour, the proposed change, the measurement and the failure that would stop the release. Add one example where speed improves and quality falls.

**Evidence to keep.** Save the proposal before running the candidate. Another reader should be able to distinguish a change to generation from a change to retrieval.

## 2. Build a small reviewed set

Select six facts from at least two chapters. Write a direct question and a paraphrase for each. Add three plausible questions whose answers are absent. Include a stable ID, source anchor, permitted reader, required action and reason for each case.

**Evidence to keep.** Produce fifteen unique records. Keep related paraphrases together when splitting the collection. Mark every unresolved label openly.

## 3. Challenge the grader

Using a private copy of the first lab, design four mutations. Change the quantity, the unit, the source and the scope of a correct statement. Add two valid rewrites. Predict which checks should fire before running the suite.

**Evidence to keep.** Record expected and observed outcomes for all six changes. Explain one weakness of a purely textual test.

# Chapter 2 · Statistics for evals

## 1. Calculate from the rows

A trial contains 80 questions. A human labels 56 answerable. The service attempts 53 answers and attempts 7 on unanswerable questions. Reconstruct the four cells. Calculate accuracy, answer precision, answer recall and F1. Then make refusal the positive class.

**Evidence to keep.** Give each result a numerator and denominator. State which number you would show a team worried about unjustified answers.

## 2. Match two releases

Versions A and B share 60 questions. Thirty-nine pass both, nine pass only B and four pass only A. Find the remaining count, both pass rates, the absolute difference and the exact two-sided paired result. Explain the interpretation without using the word “proof.”

**Evidence to keep.** Show the four paired counts and a short decision memo. Include a minimum practical gain and one blocking condition.

## 3. Separate instability from coverage

Run one fixed collection three times against a locally available model. Record individual outcomes, mean pass rate and sample standard deviation. Identify questions that switch status. Group questions sharing the same source fact.

**Evidence to keep.** Report distinct questions, source groups and total calls separately. Explain which number would increase if you only repeated the same questions.

# Chapter 3 · LLM-as-judge

## 1. Write and revise a rubric

Select twenty short answer-and-source pairs for development. Include at least four supported paraphrases, four missing qualifiers, four additions and four genuine ambiguities. Write an initial support rule and label the examples before consulting a model.

**Evidence to keep.** Preserve version one, a disagreement log and version two. Each change should correspond to a specific observed error.

## 2. Audit a local judge

Reserve at least twenty different examples for an audit. Use your local Ollama model through the adapter from Chapter 3. Preserve human labels separately. Record model identity, judge prompt, parse failures and repeated attempts.

**Evidence to keep.** Report a human-by-judge table, coverage, conditional agreement, false passes and manual review count. Describe whether this judge can rank a queue or approve a release.

## 3. Test preference bias

Prepare six pairs of answers. Hold their factual content constant and vary length in three pairs. Use a subtle factual mistake in the other three. Blind the author and run both orders. Include a tie option.

**Evidence to keep.** Record both slot choices and the restored candidate IDs. Explain what you cannot conclude about self-preference from a single model family.

# Chapter 4 · Evaluating RAG

## 1. Freeze a fifty-question collection

Use the supplied drafts or substitute questions based on your own books. Review the source for every case. Map required facts to groups of acceptable passage IDs. For example, a group can contain two locations for the same fact. Distinct required facts belong in separate groups.

**Evidence to keep.** Save the edition, fifty unique decisions, positive and negative counts, mapped groups and reviewer status. Exclude unresolved labels from release claims until reviewed.

## 2. Compare the rankings

Choose one change to ranking. Save ordered IDs for both versions. Measure recall and reciprocal rank at cutoffs one, three and five. Separately measure the fraction of multi-source questions that receive every required fact in the final prompt.

**Evidence to keep.** Document one ranking improvement that helped the final answer and one case where a later stage limited the benefit. If no such case occurs, report that observation.

## 3. Replay a failure

Select five difficult questions. Freeze all generated answers. Review material claims, required facets and individual links. Repeat generation with reviewed context. Identify the earliest failure at each stage where the result changes.

**Evidence to keep.** Save per-case notes and a matched comparison. State whether any answer was faithful to the wrong source.

# Chapter 5 · Serving AI over HTTP

## 1. Draw the event contract

Define valid states for a request with partial text, a citation, a terminal error and a successful completion. Document whether a client can retry after each state. Choose rules for an unknown event and a missing terminal message.

**Evidence to keep.** Show three traces covering completion, a timeout after text and a disconnected client. Verify that an interruption cannot be mistaken for a successful answer.

## 2. Verify user boundaries

Use two local test identities and disposable credentials. Check an expired token, a token intended for another service and a valid identity attempting to open an unassigned sample document. Keep one verified success alongside each rejection.

**Evidence to keep.** Record safe status codes and test identifiers. Confirm that rejected requests receive no private text. Keep every real credential out of recorded output.

## 3. Measure the queue

In your own controlled environment, select a small request budget. Measure first visible text, final evidence time and remaining active work after cancellation. Compare a single worker with the concurrency policy you intend to use.

**Evidence to keep.** Give the measured workload and machine details. Explain how you would enforce a shared per-reader allowance with more than one worker.

# Chapter 6 · The chat UI

## 1. Preserve answer identity

Start the local reading room. Ask the Atlas question, then ask a question absent from the model double. Rate the older answer negatively, change the choice and rate the second answer. Inspect the stored rows.

**Evidence to keep.** Show anonymised turn identifiers and the final choices. Explain what remained after a rerun and what disappeared after a new session.

## 2. Review citations on a phone

Display a direct answer and a two-source comparison. Check citation placement, keyboard overlap, long titles, dark mode, focus order and the unavailable-edition state. Repeat with enlarged text. Inspect the incomplete-stream view.

**Evidence to keep.** Keep a short observation log and two carefully cropped, non-sensitive screenshots. State the exact claim each link supports.

## 3. Create a feedback review queue

Prepare ten synthetic votes with mixed causes. Distinguish content errors, evidence errors, speed, rendering and preference. Select one complaint that can become a factual case and one that requires an interface test.

**Evidence to keep.** Document the review decision, information removed, expected behaviour and destination test. Explain why feedback participation affects how you report the result.

# Chapter 7 · Packaging

## 1. Rebuild in isolation

Use a disposable project and the files in Chapter 7. Inspect the build context and generated Compose configuration before starting it. Record the difference between an app that is alive and one ready to answer.

**Evidence to keep.** Save health results, safe release identifiers and the observed presence or absence of model weights. Identify the simulated checks in the rehearsal.

## 2. Recover a record

In an isolated copy of your own Shelf database, store a synthetic vote and a known citation. Recreate only the application container. Restore a backup into a separate test database and check the same records again. Preserve your original data.

**Evidence to keep.** Record both verification steps and the elapsed time to a working answer. Document which information could have been lost since the backup.

## 3. Inspect operational logs

Trace one successful request and one controlled timeout by request ID. Review the records for unexpected secrets, question text, source text and account details. Keep safe categories and durations.

**Evidence to keep.** Present a timeline with separate queue, search and generation times. Identify any overlapping intervals.

# Chapter 8 · Deploying to the cloud

## 1. Fit the service to a budget

Measure actual prompt length, output length, warm generation time and memory under load. Compare your current local machine with a hosting option you can use within your budget. Check the current limits on the provider’s own page.

**Evidence to keep.** Record dated limits and a capacity estimate for three simultaneous readers. Do not activate paid resources for this exercise.

## 2. Rehearse a controlled release

Use a staging repository and a target you are authorised to manage. Review the inactive workflow, confirm its paths and choose a protected deployment environment. Demonstrate that a failed test prevents the request step. Restore a passing revision.

**Evidence to keep.** Preserve the tested commit, job result and actual deployed revision. Keep hook URLs and credentials private. Identify any automatic trigger that could deploy independently.

## 3. Verify the public boundary

Before publishing, use only an authenticated application with approved demonstration content. Check HTTPS, the signed-out view, one supported question and a protected source from an independent connection. Rehearse returning to a compatible revision.

**Evidence to keep.** Record reachability, readiness, successful answer, usable citation and recovery time. Explain whether the service sleeps and what happens when the host is offline.

# Chapter 9 · Chat with Your Documents

## 1. Freeze the release candidate

Choose an application, corpus, index, model, prompt and evaluation revision. Write the release rules before measuring. Preserve one manifest containing every relevant identity. Confirm that your data directory excludes the case file.

**Evidence to keep.** Recreate the index from the documented inputs or verify a known snapshot. Show two source anchors and one authorised negative case.

## 2. Produce a defensible score

Run all fifty reviewed cases. Reconcile missing rows, duplicate IDs, timeouts and unresolved results. Reconstruct every headline number from individual records. Inspect all changes compared with the baseline.

**Evidence to keep.** Publish only the approved summary and safe examples. Put the numerator, denominator, limitations and measured release in your README. Retain the full evidence privately.

## 3. Demonstrate Gate B

Open the public application on another device. Ask a supported question, a comparison and an unsupported question. Open the sources. Record a vote. Demonstrate an appropriate rejection and show the completed CI run for the deployed version.

**Evidence to keep.** Complete the Gate B record. Explain one unresolved product limitation and one measured improvement. Leave missing evidence clearly marked pending.

# Final review

The first project is the evaluation study in Chapters 1–4. It should contain a reviewed dataset, a calibrated judge and a matched comparison.

The second project is the delivery and capstone work in Chapters 5–9. It should contain your own Shelf v3 implementation, a controlled release and a reproducible public summary.

Keep Part 6 on hold until you have finished this workbook, verified the live URL and published the measured result in your GitHub README.
