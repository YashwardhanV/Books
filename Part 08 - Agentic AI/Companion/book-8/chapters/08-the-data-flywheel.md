# 8. The data flywheel

## What you will build

A reader gives a thumbs-down to the seven-day answer. You will follow that signal through consent, a review queue, a synthetic reproduction and a release comparison. You will build a small intake program that handles duplicate events and preserves a reader's decision to withhold content. Then you will assemble the evidence needed to decide whether Shelf v6 passes Gate C.

## Java bridge

> Think of an issue tracker connected to a JUnit suite. A bug report describes a symptom. A developer reproduces the behaviour in a small test and commits the repair. The original ticket can contain information that should never enter the source repository. Your feedback pipeline needs the same separation between a private report and a reusable test.

## Concepts

### A thumbs-down is an observation

A reader hears “seven days,” opens the voice schedule and presses the negative feedback button. Another reader hears the correct answer but presses the same button because the speech was too slow. A third reader taps it accidentally while trying to open the citation.

The three events look identical in a simple counter. Their causes differ. A **feedback signal** is evidence about an experience. A **label** is a reviewed description of a property you want to measure. The distinction matters because the repair depends on the property.

A **data flywheel** is a repeated process in which observed problems produce better tests, those tests guide changes and later observations check whether the changes helped. The value comes from making a future decision better. Simply collecting more conversations creates storage and review obligations.

Begin with one traceable question. Which behaviour should a later release preserve or change because of this report? If you cannot answer yet, create a review item. It is acceptable for a candidate case to remain unresolved while you seek evidence.

### Define the lifecycle of one event

A feedback event arrives with an identity. Intake checks whether the event has already been recorded. It records the minimum permitted information and creates a pending case. A reviewer then decides whether the signal describes a reproducible failure, a preference, a duplicate or an unresolved issue.

A reproducible failure receives a synthetic example and an expected outcome. A second review can check the example's interpretation when needed. The evaluation suite loads the approved case. A baseline run verifies the original failure. A candidate run checks the proposed repair.

After release, observe the relevant category again. A technical improvement in a fixture may leave the reader's complaint untouched. The agent might now cite the right rule while the voice interface still speaks an earlier answer. Preserve a way to follow the symptom across components.

An event, an incident and a test case have different identities. Twenty readers can report the same missing schedule. Those reports might point to one incident. That incident might deserve three cases covering ordinary retrieval, a stale cache and the spoken interface.

Conversely, one report can describe several failures. “It took forever and quoted the wrong chapter” involves latency and evidence. A single test checking only the answer could close the report while leaving the delay unresolved.

### Ask for a specific kind of permission

**Consent** here means an informed choice about a defined use of information. A user requesting an answer has expressed a desire to receive that answer. Additional uses such as retaining their question for evaluation need their own clearly explained basis and controls.

For this teaching design, separate service operation from optional content review. Explain what a rating records, whether question text will be included, who may inspect it and how long it will remain available. Give the reader a way to decline additional content sharing.

A useful interface might allow a rating alone. A separate option could invite the reader to share a redacted example for review. Make the default and the effect of each choice clear. Avoid asking for unrelated permissions in the same control.

A refusal to share content must have an observable effect. The private text should stay out of the review store, downstream exports and model-based analysis. An empty text field in the main table provides little reassurance if a background job copied the original transcript elsewhere.

Distinguish a rating submitted without content from a decision to send nothing at all. If the reader elects to send nothing, there is no feedback event to process. The example below assumes the reader chose to submit a rating. Its consent flag controls the optional topic.

This chapter describes an engineering design for a study project. Real deployments need policies appropriate to their users, setting and applicable requirements. Minimize what you collect even when a reader volunteers a detailed report.

### Make a candidate for every submitted negative rating

The syllabus asks for every thumbs-down to become an evaluation case. An automatic final label would make a mistaken tap into a permanent rule. A better interpretation creates a tracked candidate at intake and requires an explicit disposition before it can influence a release.

A **disposition** is the recorded decision about what happened to the candidate. It might become an approved regression, join an existing case, enter a usability review or close with insufficient evidence. Record why. A missing item and an intentionally closed item should look different in your counts.

A submitted rating with content withheld can still create a minimal pending record when the stated product policy permits it. It need not contain a question, a passage or a retrievable conversation link. A reviewer may later associate it with a broad synthetic coverage check if enough permitted information exists.

Sometimes there is too little information. Preserve that uncertainty. A made-up reproduction presented as the reader's actual complaint would distort your evidence. The team can add a general test based on a recurring pattern while recording that this particular rating remained unresolved.

The release report should count received ratings, unique events, approved cases, linked duplicates and unresolved candidates. These counts need not match one another. They should reconcile through recorded transitions without silently dropping difficult reports.

### Keep the private original separate

A production event can contain a name, a private title, a unique quotation or a sequence of questions that identifies the reader. A regression example usually needs a much smaller structure. For our failure, it needs two similar schedules and a question that distinguishes their subjects.

Replace personal documents with fictional cards. Replace the reader's phrasing with a short synthetic question that preserves the relevant ambiguity. Replace identifying dates with a controlled reference time. Preserve relationships such as which revision was effective and which reader had permission.

This process is called **minimization** when you remove unnecessary detail. A **synthetic reproduction** is a new example constructed to exhibit the same technical condition. A good reproduction can often be published in a test repository without carrying the original private material.

Check whether the reproduction really fails on the old release. If it passes, the simplified example may have removed an important condition. Perhaps the original issue required a warm cache, a corrected subject or an interrupted playback. Review only the permitted evidence when refining the example.

A link back to the private report can itself carry risk. Keep any necessary mapping in a restricted system and give it a retention period. The repository can use an independent case identifier. A reviewer should be able to reproduce the technical failure after the original report expires.

### Triage by evidence and consequence

**Triage** is the process of deciding which reports need attention, who should investigate them and how urgently. Start with the potential impact. A possible disclosure of private notes deserves a different response from an awkward sentence in a spoken summary.

Give reviewers a small list of categories. Useful starting points are retrieval, applicability, generation, citation, authorization, latency, interface, cost and unknown. Admit multiple labels when the evidence supports them. Avoid a category system so detailed that two reviewers rarely choose the same label.

For the seven-day answer, the trace may show that the reader selected the text schedule. That observation supports an applicability problem. If the trace shows the correct 48-hour passage reaching the answerer, inspect generation or later presentation. The same visible answer can lead to different repairs.

A report may require immediate containment before detailed evaluation. If an authorized test reveals private data in a shared cache, protect affected material and follow the incident process. Creating a regression case remains important, but it does not contain the current impact.

A small team can prioritize with a short reasoned note. “Potential cross-reader exposure, reproducible on a synthetic fixture, affects cached answers” is more actionable than a mysterious score of 94. Keep the evidence and uncertainty available to the person making the decision.

### Write labels someone else can reproduce

A **labelling guide** defines the categories, examples and decision rules used by reviewers. For applicability, require evidence that the returned passage concerns a different subject, edition or time interval. For generation, require evidence that correct support reached the answer stage and the output changed its meaning.

Include examples near the boundary between categories. A correct answer with the wrong displayed citation belongs to citation handling. A correct displayed answer with stale speech belongs to presentation. A missing passage caused by a timeout belongs to availability. These distinctions tell different teams where to start.

Have two reviewers independently label a small shared set when possible. Suppose they agree on 42 of 50 reports. The observed agreement is 84 percent. Inspect the eight disagreements. A high overall rate can hide systematic confusion within a rare category.

If both reviewers label almost everything unknown, agreement may be high while the guide remains unhelpful. Examine how often each category is used and whether the resulting decisions change the investigation. Clarify ambiguous definitions and record the guide version.

An **adjudication** resolves a disagreement through a defined review process. Keep the original judgements and the reason for the final decision when appropriate. Future reviewers can learn from the difficult examples without inheriting the private report.

### Avoid learning only from complaints

Readers who submit feedback are a selected group. Some complain after small delays. Others leave silently when the first answer is wrong. A change in the visibility of the feedback button can change your observed negative rate even when the underlying model stays the same.

Suppose release A serves 1,000 questions and receives 20 negative ratings. Release B serves 1,200 and receives 18. The observed rates are two percent and 1.5 percent. The reduction is half a percentage point. It is also a 25 percent relative reduction from the original rate.

Now suppose the new interface hides the rating button during spoken playback. Voice users may submit fewer complaints because they cannot easily reach the control. The arithmetic remains correct. Its interpretation as a product improvement becomes questionable.

Track opportunities to submit feedback, the number of rated questions and the number of accepted questions. Among 100 ratings, 20 negatives means twenty percent of ratings. Among 1,000 questions, the same 20 negatives means two percent of questions. Label the denominator every time.

Use additional evidence from representative synthetic evaluations and permitted operational outcomes. Where appropriate, review a separately authorized sample that includes successful requests. Keep the review process consistent across releases. A complaint queue alone cannot estimate overall answer accuracy.

### Keep a stable comparison set

A **regression set** contains examples of behaviour you want to preserve. An old failure usually joins this set after confirmation. A **holdout set** contains examples reserved for an independent assessment. Keep it away from repeated prompt and routing adjustments.

Group near-duplicates before splitting examples. Ten paraphrases of the same incident should rarely be scattered across development and final assessment. A system may memorize the pattern and appear to generalize. Grouping by incident or underlying source makes the comparison more meaningful.

As your suite grows, preserve a fixed core and report the new cases separately. A release scoring 90 percent on 100 easy questions and another scoring 85 percent on 200 harder questions are difficult to compare directly. Run both releases on the same versioned set.

Keep the case version, scorer version, model revision, prompt revision and collection snapshot with each result. The values identify what you actually measured. Without them, a difference may reflect a new source or a changed scoring rule.

## Build it

*Checked: 15 December 2026 · SQLite and Pydantic v2. See the source notes.*

### Accept ratings without double counting

This example uses SQLite, a database stored here entirely in memory. The primary key identifies a submitted feedback event. The database will accept one row for that identity. A repeated delivery leaves the original row unchanged.

The fixture's consent flag controls whether the synthetic topic can be retained. A withheld record stores only a locally assigned event number, a generic marker and a pending status. No text or real reader identity enters the example. In a real intake path, omit declined fields before transmission.

After intake, the program illustrates a separate reviewed expectation using a fake model. The expected value comes from our fictional published voice rule. The script never infers the correct duration from a thumbs-down.

Run `uv run python code/ch08/feedback.py` from the book directory.

```python
import sqlite3
from typing import Literal

from pydantic import BaseModel, ConfigDict


class Vote(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    event: int
    consent: bool
    topic: Literal["voice", "text"]


def accept(db: sqlite3.Connection, vote: Vote) -> None:
    topic = vote.topic if vote.consent else "withheld"
    with db:
        db.execute(
            "INSERT INTO cases VALUES (?, ?, 'pending') "
            "ON CONFLICT(id) DO NOTHING",
            (vote.event, topic),
        )


def fake_model(release: int) -> str:
    return "48 h" if release == 2 else "7 d"


def queue() -> sqlite3.Connection:
    db = sqlite3.connect(":memory:")
    db.execute(
        "CREATE TABLE cases("
        "id INTEGER PRIMARY KEY, topic TEXT, state TEXT)"
    )
    return db


def demo() -> None:
    db = queue()
    for n, allowed in [(1, True), (1, True), (2, False)]:
        accept(db, Vote(event=n, consent=allowed, topic="voice"))
    for row in db.execute("SELECT * FROM cases ORDER BY id"):
        print(*row)
    expected = "48 h"
    for version in (1, 2):
        print(version, fake_model(version) == expected)
    db.close()


if __name__ == "__main__":
    demo()
```

**Expected output**

```text
1 voice pending
2 withheld pending
1 False
2 True
```

### Read what the queue tells you

The input delivers event one twice. The database contains one row for it. Event two withholds its topic. Its stored value is withheld. Both records remain pending. The output therefore gives you two unique candidates from three delivery attempts.

The last two lines show a manually reviewed expectation evaluated against two fake releases. The first returns seven days. The second returns 48 hours. The old release fails and the new one passes. Nothing about that result automatically approves the pending rows.

The separation is deliberate. Intake acknowledges that a reader reported something. Review establishes a testable expectation. The release gate compares a candidate against that expectation. The companion test links one reviewed example to its candidate. A real service can assign different permissions to each stage.

An in-memory database disappears when closed. It is suitable for an isolated test. A deployed service needs durable storage, controlled access, backups appropriate to its retention policy and a way to resume interrupted processing.

### Handle duplicate delivery and changing choices

A phone may submit a rating, lose the acknowledgement and send it again. Use the same event identity for the retry. A reader pressing the button on a different answer creates a new event. Reusing one identity for all events from the same reader would discard valid reports.

The example ignores any later row with a matching primary key. A production system should also distinguish an identical retry from conflicting content under the same identity. A conflict may need a controlled error and investigation. Keep sensitive payloads out of that error.

An updated privacy choice is a separate operation. A later request to withdraw optional content must reach the relevant retention and deletion process. Treating it as a duplicate submission would leave the original information unchanged. Document the behaviour for derived records and restricted mappings as well.

Consider a crash after storing the event but before creating an external review task. You need a way to discover the pending row and retry task creation. One approach records the event and a pending work item in one transaction. A worker later delivers the work using a stable identifier.

This pattern is often called a **transactional outbox**. The durable record describes work to send after the transaction commits. Delivery may happen more than once. The receiver still needs an idempotent decision. The benefit is that an acknowledged event cannot silently lose its pending work during that gap.

### Turn one report into a regression

Give the approved synthetic case an independent identity such as retention-voice-02. Its collection contains a voice note pointing to V2, a 48-hour V2 schedule and a seven-day T2 schedule. The initial cache is empty. Both schedules are visible to the fictional reader.

The input asks for the voice duration. The required result is a supported answer of 48 hours. The evidence must include the voice note and V2. The unrelated text schedule cannot supply the duration. The tool record must show a permitted resolution of the voice reference.

Run the earlier release unchanged. Suppose it opens T2 because both pages contain the word checkpoint. Record that observed failure. The proposed repair follows the explicit reference. Run the new version on the same case. Now inspect the evidence identifiers as well as the number.

Add a neighbouring case. Remove V2 while leaving T2 available. A repair that simply hard-codes 48 hours will fail the missing-evidence expectation. A third case can change the approved duration in a new synthetic revision. The agent should follow the new evidence.

These neighbours check the principle behind the repair. A single memorized answer can satisfy one example. It cannot satisfy the entire family when the correct behaviour depends on visible evidence.

### Read the release report in pairs

Imagine a fixed core of 120 evaluations. Both releases pass 100. The candidate repairs twelve cases the baseline missed. It breaks three cases the baseline passed. Both fail the remaining five. The counts add to 120.

| Baseline | Candidate | Cases |
|---|---|---:|
| Pass | Pass | 100 |
| Fail | Pass | 12 |
| Pass | Fail | 3 |
| Fail | Fail | 5 |

The baseline passes 103 of 120, about 85.8 percent. The candidate passes 112, about 93.3 percent. The net gain is nine cases or 7.5 percentage points. Fifteen cases changed their result. Review the three losses before deciding what to do.

Suppose all three involve unnecessary repeated reads. The quality improvement may still violate the trajectory requirement for the affected cases. Alternatively, one loss could involve a private marker appearing in a shared log. That single failure blocks the release under our defensive policy.

Compare resource use on the identical workload. Suppose total processing units rise from 30,900 to 32,480. That is 1,580 additional units. Cost per successful case changes from 300 to 290 units. More questions succeeded, so efficiency improved even while total work increased.

A daily capacity limit still cares about the higher total. The cost report and the quality report answer complementary questions. The release decision must check both the budget and the intended reader experience.

### Separate the evidence needed for Gate C

Gate C has two central requirements in your series plan. Your own Shelf evaluation gate must run green in GitHub Actions. Your feedback path must turn a submitted negative rating into a case that can influence the next release. The example package demonstrates the techniques. Your repository provides the evidence.

For the first requirement, identify the actual commit and evaluation suite. Preserve the successful job result. Also retain evidence that a deliberately failing candidate produces a failed check. Confirm that the intended branch requires the check when you depend on it to prevent a merge.

For the second requirement, submit a synthetic rating through your actual interface. Trace it to a unique review item. Review the permitted information, create a synthetic example and run the earlier behaviour against it. Record the failure. Then show that the corrected candidate passes the same check.

Check the wider v6 milestone as well. Locate one failed run in the trace viewer. Show the first failed operation and final outcome. Demonstrate your defensive set with both permitted and rejected cases. Open the per-question cost ledger and reconcile an example with its attempts.

Keep the release evidence narrow and reproducible. A useful portfolio demonstration can use public synthetic cards, a redacted trace and an evaluation summary. Real student conversations are unnecessary for showing the engineering work.

### Decide when to reverse a release

A **rollback** restores an earlier known version when the candidate causes unacceptable behaviour. Plan which components must move together. A model, prompt, cache key and index revision can depend on one another. Restoring only one component may leave incompatible state.

Define conditions before rollout. A verified unauthorized effect calls for immediate containment. A rising degraded rate may call for pausing the rollout while you investigate. A small change in an uncertain feedback rate may justify additional observation.

Record the version that actually handled each request. During a gradual release, traffic may reach more than one version. A single release label on a daily chart can obscure the affected group. Use controlled version labels and compare similar tasks.

After a rollback, preserve the candidate's failing case. Explain the repair and rerun the relevant adjacent cases before another rollout. A rollback protects current readers. A regression test protects the next group.

## What goes wrong

### Every thumbs-down becomes a factual correction

The agent starts changing correct answers because some readers disliked the voice. Separate raw events from reviewed labels. Require evidence about the failing component and allow a preference or unresolved disposition.

### A duplicate becomes a trend

A network retry creates several identical review items. Use a stable event identity and an atomic uniqueness check. Count delivery attempts separately from unique reports. Preserve multiple genuine reports of the same underlying incident.

### The test repository contains private details

A reviewer copied a real transcript into a fixture. Restrict the affected material and follow the relevant response process. Build a synthetic reproduction that preserves the failure conditions. Check history and derived artifacts when assessing exposure.

### A new score compares different suites

The candidate ran on a larger collection with a new rubric. Rerun both versions on the same frozen set and scorer. Report performance on newly added cases separately before drawing a release comparison.

### The queue grows while the dashboard looks healthy

The service acknowledges ratings but the review worker has stopped. Track the age of the oldest pending case and the number of unprocessed items. Reconcile intake against completed dispositions and verify recovery after a worker restart.

## Interview corner

**How does a negative rating become an evaluation?**

I create a unique review item, inspect only permitted evidence and identify the observable failure. I build a synthetic case with a reviewed expectation, reproduce the old failure and gate the candidate on that case.

**How do you avoid overfitting to user feedback?**

I group related incidents, keep an independent assessment set and compare releases on a stable core. I also examine feedback coverage because people who complain may represent a narrow group.

**What evidence would convince you to release Shelf v6?**

I want a passing required job on the actual commit, a demonstrated regression block and a working feedback path. I also check defensive outcomes, trace continuity, accounting coverage and the unresolved risks.

## Shelf step

Open your v5 reading path and follow one synthetic spoken question through the completed v6 design. The same authenticated scope should govern retrieval, citation viewing and cached answers. The trace should show the operations. The ledger should explain their cost.

Now follow its negative rating. The intake record should survive a retry without duplication. The reviewed case should preserve the failure without retaining unnecessary private material. The CI job should load that case and report its outcome and trajectory.

Keep the successful GitHub Actions run and feedback demonstration together with the release report. That evidence closes Gate C. Until you have it, describe the work as a candidate implementation. A finished chapter or a passing demonstration program cannot certify your own deployment.

Part 9 changes frameworks, model training and serving choices. Your cases give you a stable way to judge those changes. When a new implementation answers the voice question, you can ask which evidence it used, how much it spent and what happened on failure.

That is the lasting value of this volume. When a reader next says “That answer was wrong,” you have a way to listen, investigate and show whether the repair worked.

## Recap

- Treat a submitted rating as a signal that needs review.
- Preserve content choices and track every candidate to a disposition.
- Reproduce confirmed failures with minimal synthetic examples.
- Compare the same cases in pairs and inspect newly broken behaviour.
- Close Gate C with evidence from your own repository and feedback path.

## Workbook pointer

Exercises: Workbook 8, Chapter 8.
