# 4. When to fine-tune

## What you will build

A reader rejects a flashcard that says “seven days” instead of “48 hours.” You will diagnose several routes to that mistake, compare prompting, retrieval and training, and build a paired report that exposes regressions. You will decide when a training run is worth the effort. You will also learn how to judge the resulting model.

## Java bridge

> A report shows the wrong total. The SQL may have selected the wrong rows. The caller may have supplied the wrong date. The calculation itself might be wrong. Rewriting the calculation helps only one of those cases. Trace a generated answer back through its input before choosing what to change.

## Concepts

### One bad card, four different causes

Read this card slowly. The question asks how long a spoken lesson stays available. The answer says seven days. The reference opens schedule T2, which says exactly seven days for typed reading.

In the first possible history, the search index has no voice schedule. A fresh export left out an entire folder. Search supplies the only related rule it can find. Changing how the model writes answers leaves the missing record missing.

In the second history, both schedules exist. Search finds the correct entry, but a formatting function removes the heading that says voice. The model receives two bare durations without the conditions that distinguish them.

In the third history, the model receives the right evidence with its heading. The prompt asks for a card that represents the entire book. The model combines a question from one passage with an answer from another. A narrower instruction and one passage per request may solve the problem.

In the fourth history, the model receives a single clear passage and an explicit instruction. It regularly drops exceptions and substitutes common values across unrelated topics. Several prompt designs fail in the same way. This pattern is a candidate for training.

The visible answer alone gives you no way to choose among those histories. Capture the permitted evidence identifiers, the text that actually reached the model, the instruction revision and the raw response in a controlled reproduction.

When private material cannot enter a debug record, create a synthetic example with the same structure. Two conflicting schedules and one missing heading can reproduce a surprising number of errors. A good reproduction preserves the decision that failed.

### Three ways to change the next answer

**Prompting** changes the instructions, examples or context supplied for a model call. You keep the model parameters fixed. A parameter is a numerical value the model learned during training.

**Retrieval-augmented generation**, or RAG, finds relevant external information and supplies it during generation. You can update a source, adjust a ranking rule or improve the way evidence reaches the model.

**Fine-tuning** takes a trained model and updates parameters, or a smaller set of added parameters, using examples. The aim is to change the behaviour the model tends to produce on future inputs.

The three methods can work together. A tuned model still benefits from clear instructions. It can still use retrieved evidence. A strong retrieval system can still need a model that knows how to turn a technical paragraph into a useful question.

For Shelf, the current schedule belongs in a versioned source. The instruction tells the model to create one card that preserves conditions. Training might teach a small model to follow that instruction consistently across a range of subjects.

Imagine tomorrow's rule changes to 36 hours. Updating a source and rebuilding the relevant index entry gives the application an identifiable new fact. A model trained to recall 48 hours from memory might resist the update. The old lesson becomes a source of errors.

A useful evaluation includes changed facts. Replace the familiar duration with a clearly marked fictional value, such as 31 hours. A model that still says 48 may be relying on memory or a previous example. Inspect the supplied context before attributing the effect to training.

### Begin with an instruction you can evaluate

“Make good flashcards” is a difficult instruction to diagnose. Good could mean concise, challenging, thorough or suitable for a particular exam. Two reviewers can reasonably disagree about the same answer.

For this book a good card tests one idea. The front names enough context to make the question answerable by itself. The back follows from the approved extract. Necessary conditions, quantities and units survive. The question gives away no essential part of the answer.

Consider the passage “Only a draft's author can rename it.” A weak question asks “Who can rename it?” The pronoun relies on a paragraph the reader may never see again. “Who can rename a draft?” survives a shuffle through the deck.

Now consider “A cover larger than four megabytes is skipped.” A card saying “Covers of four megabytes or more are skipped” changes a strict comparison into an inclusive one. The difference affects exactly the boundary many readers need to remember.

A **few-shot prompt** includes a small number of examples showing the desired behaviour. One example can demonstrate how to preserve a strict comparison. Another can show how to include the subject in the question. Each example consumes space in every request.

Keep examples away from the final evaluation groups. Showing a near-copy of the test answer inside a prompt is another way to leak the result. A comparison can be misleading even when no model weights change.

### Check retrieval with an ideal passage

An **oracle experiment** supplies the evidence a knowledgeable reviewer would have selected. It asks how the generator behaves when one upstream problem is removed. It creates a diagnostic comparison under controlled conditions.

Suppose the ordinary system produces 54 acceptable cards from 100 questions. With reviewer-selected evidence it produces 82. The difference suggests that evidence selection or presentation deserves attention. It does not prove that a particular search algorithm will recover all 28 cases.

Inspect the cases that still fail with the ideal passage. Perhaps ten lose conditions, five ask two questions and three invent facts. These remaining failures give you a more focused target for a prompt or training experiment.

Check whether the ideal passage also changed length, order or formatting. A shorter extract may help by removing distractions. If so, a packing change could be more valuable than a new retriever.

A **packing policy** chooses which passages and headings fit into the model's input. It may remove duplicate text, preserve section names or reserve room for the answer. The last few lines often contain exceptions. Truncating those lines can erase the meaning of an otherwise relevant paragraph.

Test the exact text after tokenisation and length limits. A retrieval trace showing the correct source identifier does not establish that the relevant words survived all the way to the model.

### Decide whether behaviour repeats

Fine-tuning becomes interesting when you can describe a recurring transformation. For example, given a passage with a rule and an exception, generate one question whose answer preserves the exception.

Collect examples from different subjects. An import limit, a review deadline and an eligibility rule can share the same logical structure. If every training example concerns voice checkpoints, a model can succeed by recognising familiar words.

A good dataset varies the surface details while keeping the desired behaviour consistent. Some answers are numbers. Others are roles, ordered steps or conditions. Some passages contain tempting but unrelated facts. Reviewers should agree on which information the card must retain.

Pay attention to negative cases. A paragraph that names a schedule without stating its duration cannot support a duration question. If your output contract requires a card every time, the model has an incentive to invent one.

You can keep those inputs out of a narrowly defined drafting task by requiring an evidence check first. You can also extend the contract to include an abstention outcome and train examples of it. Those are different products. Decide which you are evaluating.

Our hands-on lab uses the first approach. It expects a permitted, sufficient passage and generates one card. A separate end-to-end evaluation must verify that insufficient passages never reach it as valid requests.

### Compare the cheapest credible interventions

| Observation | First experiment | Keep fixed |
|---|---|---|
| Missing rule | Repair indexing | Generator |
| Wrong heading | Preserve context | Search results |
| Vague question | Add one example | Evidence |
| Repeated lost condition | Try an adapter | Held-out groups |
| Invalid save | Fix application logic | Model |

The order matters because the cheaper experiments teach you what a later training run should target. A strong baseline reduces the chance that an expensive model update gets credit for an easy instruction change.

A **baseline** is the reference system against which you measure an intervention. Keep your best reasonable prompt as a baseline. A weak prompt can make nearly any carefully prepared training demonstration look impressive.

Include a deterministic alternative where it makes sense. A table with explicit question and answer columns may need only a formatter. A template can preserve exact identifiers and units at almost no generation cost. A model can add value when the source is free-form prose.

### Account for the work outside the GPU

Imagine preparing 240 approved examples. At four minutes per example, first review requires 960 minutes, or sixteen hours. A second reviewer checks a quarter of them at the same speed. That adds four hours.

Suppose training uses a free notebook session. The cash charge for that session can be zero. The twenty hours of review remain. You still need to prepare the split, inspect failures and compare generated cards.

A model update can also create future work. A new base revision may change tokenisation or response formatting. An old adapter might need a fresh compatibility check. A changed product requirement can make carefully reviewed examples obsolete.

Estimate the benefit in the same units. Suppose the tuned model saves twelve seconds of editing per accepted card. At 300 cards per month, that is 3,600 seconds, or one hour each month. Twenty hours of review would take twenty months to recover before maintenance.

At 3,000 cards per month, the same saving becomes ten hours. The arithmetic changes with volume. A reduction in serious factual mistakes may justify the work even at lower volume, but it needs separate evidence.

Distinguish a shorter prompt from a cheaper system. Training can internalise part of a formatting convention and reduce repeated examples. If the tuned model needs more retries or a larger server, the total cost can rise.

A practical estimate includes preparation, training, evaluation, serving, monitoring, refreshes and retirement. Retirement includes removing outdated model copies and identifying clients still using them. A forgotten adapter can keep old behaviour alive long after a release changes.

### Define success before seeing the candidates

A **rubric** is a set of explicit scoring rules. For a flashcard, record whether the object parses, whether the question stands alone, whether the answer is supported and whether important conditions survive.

Separate serious failures from preferences. A missing exception can reverse a rule. A slightly awkward sentence may be acceptable. A high average style score should never cancel a newly invented duration.

For a first project, use a simple primary outcome. A card passes when a reviewer can add it unchanged and every required fact is supported. Record individual reasons as well. A single pass flag makes counting easy. Reasons guide the next repair.

Before looking at the candidate, decide how to handle ties, missing outputs, timeouts and conflicting reviews. A reasonable end-to-end measure counts a timeout as a failed attempt. An analysis of generated prose can report it separately. Label the denominator in each report.

Choose a stopping rule for model selection. You might allow two prompt variants and two adapter settings on a development set. Choose one candidate using those results. Preserve a separate test set for the final comparison.

## Build it

### Compare the same cases in pairs

Two systems can each pass 80 out of 100 cases while disagreeing on 40. One may fail every exception. The other may fix those exceptions and lose an equal number of direct questions.

A **paired comparison** keeps the identity of each case while examining both outcomes. Each pair belongs to one of four cells. Both pass, both fail, only the candidate passes or only the baseline passes.

The next program uses five invented reviews. It refuses an empty dataset and repeated identifiers. Strict Boolean fields prevent a text label from quietly becoming a positive judgement.

**Chapter 4 · paired.py**

~~~python
from collections import Counter
from typing import Literal

from pydantic import BaseModel, StrictBool


class Case(BaseModel):
    name: str
    kind: Literal["direct", "exception"]
    base: StrictBool
    trial: StrictBool


def fake() -> list[Case]:
    return [
        Case(
            name=str(i), kind=k, base=b, trial=t
        )
        for i, (k, b, t) in enumerate(
            [
                ("direct", True, True),
                ("direct", False, True),
                ("exception", True, False),
                ("direct", False, True),
                ("exception", False, False),
            ]
        )
    ]


def compare(rows: list[Case]) -> None:
    if not rows or len(
        {r.name for r in rows}
    ) != len(rows):
        raise ValueError("need unique cases")
    counts = Counter(
        (r.base, r.trial) for r in rows
    )
    print(
        "passes",
        sum(r.base for r in rows),
        "to",
        sum(r.trial for r in rows),
    )
    print(
        "wins",
        counts[False, True],
        "losses",
        counts[True, False],
    )
    for r in rows:
        if r.base and not r.trial:
            print("inspect", r.name, r.kind)


if __name__ == "__main__":
    compare(fake())
~~~

**Expected output**

~~~text
passes 2 to 3
wins 2 losses 1
inspect 2 exception
~~~

### Read the result through the cases

The original system passes cases zero and two. The candidate passes zero, one and three. The total moves from two to three. With five cases, that is an increase from 40 percent to 60 percent.

The paired report shows two wins and one loss. Case two involved an exception. The candidate improved direct questions while losing the only previously successful exception case. Case four still fails under both versions.

A deployment rule that prohibits new critical exception errors would block the release. A research note can still record the improvement on direct questions. The decision depends on the consequence of that lost condition.

The difference is twenty percentage points. Relative to the original two successes, the count increased by half. Stating only “50 percent better” makes the change sound larger and hides the small denominator.

### Preserve uncertainty

Imagine a larger fictional comparison with 100 independent cases. Both systems pass 70. Both fail ten. The candidate alone passes fifteen. The baseline alone passes five. The overall scores are 85 and 75.

Only twenty cases distinguish the two systems. Under a simple equal-chance model for those disagreements, ten wins would be expected on average. Fifteen looks promising. The strength of that evidence depends on how the cases were selected and related.

A paired exact sign test can compare the directions of the disagreements. Under its assumptions, the two-sided probability for fifteen or more wins or five or fewer is about 0.041. This is a statement about a specified null model.

It does not tell you the probability that the candidate is better. It does not repair biased selection. Trying many candidates and reporting only the most favourable comparison also changes the meaning of the number.

Suppose fourteen wins come from near-identical passages in one chapter. Those wins share a cause. Treating them as fourteen independent demonstrations overstates the evidence. A grouped comparison can resample whole chapters or books together.

A **bootstrap** repeatedly samples units with replacement and recomputes a statistic. In a grouped paired bootstrap, draw source groups, keep the matched outcomes inside each group and compute the score difference. Examine the spread across repeated draws.

The unit determines the claim. Giving every card equal weight estimates performance for that mix of cards. Giving every book equal weight estimates an average across books. A long textbook can dominate the first result.

With only two or three independent books, an interval can look precise while telling you little about a new subject. Report the group counts and individual outcomes. More varied evidence is often the most valuable next investment.

### Keep the reviewer unaware of the model

A reviewer expecting a tuned model to improve might forgive awkward phrasing in its answers. Remove model names from the review sheet. Randomise which candidate appears first for each case and keep the mapping elsewhere.

Give reviewers the passage, required facts and the same rubric. Ask for individual judgements before discussing disagreements. A second review of a sample can reveal whether the rubric itself is unstable.

Suppose one reviewer accepts “two days” for “48 hours” and another requires the original units. Decide whether exact unit preservation is part of the product. Apply the decision consistently and preserve the reason.

Reviewers can disagree because the question is ambiguous. In that case, revise the evaluation case for future work. Keep a record of the disputed outcome and explain any exclusion. Quietly removing difficult cases after seeing the result biases the comparison.

Use an automated judge for speed only after checking it against human decisions on representative cases. A judge can reward fluent language, copy the ordering bias or overlook a changed inequality. Keep critical factual checks visible.

### Make an intervention plan

Return to the seven-day card. Suppose the source is present, the heading survives and a good prompt fixes all direct questions. Exception questions remain poor under several prompt variants. The oracle passage makes little difference to those failures.

A targeted adapter experiment is now reasonable. Keep the source pipeline unchanged. Gather approved examples of exception handling across unrelated chapters. Freeze a rubric that distinguishes a missing condition from an ordinary wording issue.

Compare the adapter with the same base running the strongest prompt. Include a second comparison against a simple template where the input is structured enough. Record review time as well as accuracy. A model that merely shifts effort into editing may be a poor trade.

If the problem instead disappears when headings return, ship the packing fix and preserve a regression test. The fact that you prepared a training plan creates no obligation to use it.

### Plan the failure outcome too

A training run can lower loss and still produce worse cards. It can improve direct accuracy and harm abstention. It can work in the notebook and fail after conversion. Decide what you will retain when the experiment loses.

Keep the baseline, reviewed examples, split manifest, failed cases and exact configuration. A clear negative result can prevent the next developer from repeating a costly experiment. The evaluation set may remain valuable long after the adapter is discarded.

A release record should say which behaviour improved, on which evidence, at what cost and with which remaining weakness. The next chapter builds the machinery needed to obtain that evidence.

## What goes wrong

### The baseline changes during the experiment

The candidate receives a cleaner prompt and a new retrieval policy. You cannot attribute the gain to training. Recreate the comparison with one changed component and record any unavoidable differences.

### Development examples leak into the final test

A paraphrase of a training passage appears under another filename. Group related material by source family before generating questions. Check repeated text and review likely near-duplicates across splits.

### A higher average hides severe losses

Overall acceptance increases while cards about exceptions become inaccurate. Report wins, losses and outcomes by category. Apply the previously agreed critical-failure rule before considering the aggregate.

### The reviewer scores the answer from memory

A familiar schedule sounds correct despite a newer supplied passage. Make the cited evidence visible during review. Include changed-value cases that expose reliance on familiar answers.

### A free training session becomes an expensive habit

The team repeatedly labels examples and reruns experiments without tracking time. Record preparation and review hours alongside compute. Compare the cost with the measured editing time saved.

## Interview corner

**How would you distinguish a retrieval problem from a generation problem?**

I compare ordinary retrieval with reviewer-selected evidence under the same prompt. I inspect the exact packed input and classify the failures that remain.

**When does fine-tuning make sense alongside RAG?**

When the facts come from changing sources but a stable transformation keeps failing. I use retrieval for current evidence and training for the repeated behaviour.

**Why preserve the identities of paired outcomes?**

They reveal which existing successes became failures. They also let me analyse disagreement and uncertainty under the same source distribution.

## Shelf step

Keep the production answer route separate from the proposed card generator. Build an evaluation manifest that records source groups, revisions, expected conditions and the reason each case matters.

Retain one ordinary retrieval comparison and one ideal-evidence comparison. Give the training experiment only the failures within its defined scope. Preserve missing-evidence examples as tests of the outer application.

Choose your baseline prompt and write a release rule before starting the GPU session. A notebook can produce an adapter in one sitting. The evidence supporting its use starts here.

## Recap

- Inspect the supplied evidence before blaming the model.
- Establish a credible prompt and retrieval baseline.
- Train for a repeated behaviour with enough varied examples.
- Review paired gains, regressions and independent source groups.
- Count preparation, evaluation and maintenance alongside compute.

## Workbook pointer

Exercises: Workbook 9, Chapter 4.
