# Workbook 4 · Retrieval and RAG

*Part 4 : Agentic AI — practice edition*

Keep a change log with one entry per experiment. Record the question, expected evidence, input version, configuration, actual output and what changed. Use invented or public study material for examples that you share. Write your own solutions. The checks below describe behaviour you can verify.

Run the scripts from the companion's code directory as described in the README. The folder called fixtures contains the fictional Reading Room material. The model outputs in the book use controlled test doubles where indicated. Report your own live results separately.

# Chapter 1 · Conversation memory

## 1A · Find the exact boundary

Start with the three turns in window.py. Make a test for every allowance from zero to 40. For each accepted result, record the total charged units and the retained positions. Compare the result with a direct enumeration of all complete suffixes.

**Pass when** every accepted result stays within the limit, preserves chronological order and contains complete turns. A required input that already exceeds the allowance must produce a distinct failure.

## 1B · Repair a stale snapshot

Create twelve preference events across two books. Include an explicit removal and a late correction. Make two workers read a snapshot through event four. Let the first publish through twelve. Let the second attempt to publish through eight.

**Pass when** the older worker cannot overwrite newer state. Show that replay from the original events yields the same final choices. Record what happens when the event sequence skips a number.

## 1C · Survive a lost reply

Use the session journal in a disposable database. Simulate a committed reply whose network acknowledgement disappeared. Send the same request key twice. Repeat with altered input. Include another owner with a session of the same name.

**Pass when** a retry can recover one committed answer, an inconsistent key reuse is rejected and the other owner remains independent. Explain which part would still permit duplicate model computation.

# Chapter 2 · Embeddings

## 2A · Predict the order

Use the three vectors in cosine.py. Predict the nearest row under dot product, cosine and Euclidean distance. Scale the second row by a factor of five. Record which rankings change and explain why. Include a zero row in a separate failure test.

**Pass when** arithmetic and program output agree within a stated tolerance. An invalid row must produce an explicit outcome before ranking.

## 2B · Make a bilingual benchmark

Read Reading-Room-2026.md. Compose at least four distinct information needs. Express each in English, Devanagari Hindi and Roman Hindi. Add one mixed-language question with an exact rule number. Name a decisive passage and a tempting distractor for each answerable question.

**Pass when** you can justify every positive label by quoting a source sentence. Compare hit rates at one and three by language group. Report model identity, input prefixes and dimensions.

## 2C · Detect a representation change

Write a small index manifest for two embedding configurations. Give both the same dimension and different preparation rules. Attempt to query the older collection with the newer encoder.

**Pass when** an incompatible configuration is rejected before scoring. Show how a query can use the matching collection again without recomputing unchanged passages in the old one.

# Chapter 3 · pgvector

## 3A · Prove the metric

Load twenty known vectors in a disposable PostgreSQL table. Run identical questions through NumPy and the database without an approximate index. Preserve identifiers and distances. Include two exact duplicates and state how you will handle ties.

**Pass when** the rankings agree under the stated tie rule and floating-point tolerance. Demonstrate that changing the operator can change a result.

## 3B · Measure the cost of filtering

Adapt indexes.py to compare exact, HNSW and IVFFlat plans. Use the same snapshot with approximately 100%, 25% and 5% eligibility. Try three breadth settings for each approximate method. Report observed plans, returned counts, exact overlap and latency.

**Pass when** each measurement identifies the actual access path. Separate warm-up from timed runs. Do not attribute a scan to a vector index unless the plan supports that claim. Record machine and extension details.

## 3C · Borrow the same connection twice

In a new lab database, test a reader with no owner, then owners seven and eight. Give them equal text and vectors with different identifiers. Exercise commit and rollback. Repeat the check through a chapter preview.

**Pass when** the reader sees only authorised identifiers and the next transaction does not inherit the previous owner's selection. Keep a record of the restricted role used.

# Chapter 4 · Hybrid search

## 4A · Follow a rare term

Index the current guide with your lexical path. Search for L-24, a natural-language renewal question and an exact phrase. Inspect how your parser represents punctuation. Add a term that occurs in every document.

**Pass when** you can show the analysed terms, explain one ranking change using frequency or position and recover the exact identifier reliably.

## 4B · Fuse by hand

Use semantic positions R8, R7, R11 and keyword positions R10, R7, R8. Compute contributions for constants 10 and 60 without early rounding. Repeat after duplicating the first keyword result. Compare a pool of two with a pool of three.

**Pass when** your implementation and hand calculation agree, ties are deterministic and repeated identifiers cannot vote twice within one list.

## 4C · Pay for a second stage

Choose a question where a useful candidate enters late. Compare the first three results before and after pair scoring. Measure several pool sizes. If you use FakeScorer, report only mechanical ordering. Use a local pair model for quality claims.

**Pass when** you can identify the earliest stage that lost a needed passage and state how much additional time each candidate depth consumed.

# Chapter 5 · Ingestion

## 5A · Preserve difficult structure

Process fixtures/Structure.md and ch05/fixture.pdf. Include the introduction, nested sections, a heading-like code comment and a page without text. Record both reader-facing locations and machine offsets.

**Pass when** every retained quotation can be reconstructed from a declared source representation. The blank page must have an explicit extraction status and the code comment must stay inside its code block.

## 5B · Compare three splitting policies

Try fixed windows, paragraph grouping and heading-aware grouping with bounded overlap. Keep the same set of reviewed evidence spans. Record unique inputs, total indexed units, duplicate regions and how often a condition becomes separated from its exception.

**Pass when** you can justify a policy using observed evidence coverage and indexing cost. Include a long paragraph, a short section and a boundary-spanning sentence.

## 5C · Interrupt a revision

Copy the current guide. Insert a paragraph at the start, edit one condition and remove one section. Stop the indexing job halfway through. Restart it and publish the completed revision.

**Pass when** the old snapshot stays available during the failed build, removed locations disappear from fresh queries and unchanged prepared inputs are reused. Show what happens to a citation created before the edit.

# Chapter 6 · Grounding

## 6A · Break a good citation

Begin with citations.py. Independently alter the key, quotation, end position and claim meaning. Keep a record of which layer rejected each mutation. Include a correct quote paired with an incorrect universal claim.

**Pass when** you can distinguish structural, membership, span and support failures. Add a narrow semantic rule for one structured fact and document where manual review is still needed.

## 6B · Construct a refusal set

Prepare one supported question and four difficult cases. Give one insufficient context, one expired source, two equally authoritative incompatible rules and one plausible assertion with no evidence. Decide what the reader should see for each.

**Pass when** the supported question remains answerable, every unsupported decision is withheld and operational failures stay distinguishable from a lack of information.

## 6C · Replay a failure

Use a saved question and a deliberately incomplete context. Repeat with reviewed evidence alone. Then restore one distracting paragraph. Keep the model settings and output checks fixed. Record each source key that reached the final request.

**Pass when** your diagnosis identifies the earliest failing step and explains what the replay establishes. State one conclusion the replay cannot support.

# Chapter 7 · Advanced retrieval

## 7A · Preserve the question

Write five follow-ups using pronouns, one ambiguity and one negative question. Compare standalone rewrites with the originals. Include two search variants that mention different identifiers.

**Pass when** protected details survive, unresolved ambiguity leads to clarification and every original query remains available as a baseline.

## 7B · Audit a hypothetical answer

Use a deliberately wrong hypothesis about examination renewals. Compare query-only, hypothetical-only and fused retrieval. Trace source identifiers all the way to the final answer. Add a heading prefix to a separate copy of the index.

**Pass when** the hypothesis and contextual prefix can never appear as evidence by themselves. Report which route gained a relevant passage and which introduced a distractor.

## 7C · Decide whether a graph earns its cost

Link clause L-24 to the appropriate calendar. Add a second course with different dates. Use a direct lookup, a two-edge traversal and a whole-document prompt. Remove permission to one calendar and repeat.

**Pass when** all accepted conclusions carry sources for every required relationship. Explain which design you would keep for two courses and what evidence would change that decision.

# Chapter 8 · Tables and reports

## 8A · Protect the interval

Use ch08/reading.xlsx and the SQL fixture. Compare a full week, one day, an empty period and two adjacent weeks. Add a zero-minute session. Record both matching counts and calculated values.

**Pass when** both data paths agree on the included session identifiers and a row on the stop date belongs only to the following interval. Distinguish missing observations from a recorded zero.

## 8B · Review the translator

Construct ten questions covering both metrics, ambiguous dates, a missing book and an unsupported metric. Record the intended plan before calling a model. Compare every proposed field against your reviewed plan and keep execution separate.

**Pass when** unsupported requests cannot reach execution, an incorrect but valid metric is visible and accepted requests use only approved query shapes and bound values.

## 8C · Catch duplicate grain

Add tags to the session fixture so one session has two tags. Give a second distinct session the same duration. Compare a direct aggregate with an aggregate after the join. Introduce a duplicate identifier and a formula into separate workbook copies.

**Pass when** valid sessions contribute exactly once, equal durations from different sessions are preserved and malformed imports identify the affected records.

# Project I · A bilingual retrieval report

Build a small command-line search experiment over both guide revisions. Freeze a labelled set of at least 18 questions across three language or script groups. Include exact identifiers, paraphrases, edition comparisons and absent facts. Keep six questions unseen while you choose settings.

## Deliverables

- A versioned passage manifest with stable source locations and preparation settings.
- Exact, keyword, vector and fused rankings. Preserve a bounded re-ranked result.
- An experiment log with language group, decisive evidence, position, latency and observed failures.
- A one-page recommendation explaining the smallest configuration you would keep.

## Acceptance review

Prevent evidence from the wrong edition from receiving credit. Include a case where the top relevant passage lacks a required condition. Separate index overlap from relevance. Present at least two mistakes and the evidence behind your diagnosis. A report with no live model may describe pipeline behaviour only.

# Project II · Shelf v2

Extend your existing Shelf v1 service in your own repository. Ingest your authorised books, preserve revision-aware chapter locations and search with a common owner scope. Select and re-rank evidence. Verify typed citations before displaying claims. Add a separate demonstration of the bounded table report.

## Demonstration sequence

1. Begin a conversation in one edition. Correct it and continue past the memory window.
2. Restart the service and ask a bilingual follow-up. Show the request budget, selected revision and evidence.
3. Ask for an exact code. Show the two candidate lists and explain any reordering.
4. Open a chapter citation and confirm its quoted span. Publish a correction and revisit the older citation.
5. Ask an unsupported question and a conflicting one. Show the distinct reasons for withholding an answer.
6. Use two synthetic readers with identical text. Check retrieval, parent expansion, preview and cached responses.
7. Compare the spreadsheet and database totals. Explain the population, unit and boundary.
8. Replay one deliberately broken answer with reviewed context. Identify the earliest faulty stage.

## Final review

- [ ] Memory stays inside a measured input budget, including fixed material.
- [ ] The live path searches the intended pgvector collection and the lexical index.
- [ ] Re-ranking is evaluated on actual candidates and the selected depth is justified.
- [ ] Every displayed citation resolves under the reader's current permissions.
- [ ] Weak evidence yields an honest, useful response.
- [ ] The reporting path has a constrained plan, read-only privileges and reproducible totals.
- [ ] A new contributor can recreate the demo using the README and synthetic data.
- [ ] The evaluation set contains both successes and unresolved failures for Part 5.

Keep your answers and your Shelf code with your own work. The reference labs demonstrate individual mechanisms. Your project connects and evaluates them.
