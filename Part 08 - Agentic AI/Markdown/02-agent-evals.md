# 2. Agent evals

## What you will build

Two agents return the same correct answer and citations. One opens the schedule twice. You will write an evaluation that tells them apart, then connect its result to a release decision. You will also design a simulated reader who corrects an earlier question. Together these techniques let you test what the agent achieved, how it got there and whether a change deserves to ship.

## Java bridge

> A JUnit test can assert the value returned by a service. A test double can also record which collaborators the service called. Agent evaluation combines those ideas across a collection of examples. You need extra care when several different call sequences are valid. Verifying every internal method in order can turn a harmless refactor into a failing release.

## Concepts

### Decide what counts as a win

A reader asks about a voice checkpoint. The agent returns “48 hours” with two links. The response took nine seconds because the agent repeatedly opened the same card. The reader had already pressed the microphone button again. How would you score the request?

You need more than one observation. The answer was accurate. The evidence was complete. The delay harmed the experience. The repeated reads suggest a specific engineering problem. A single score of four stars hides nearly everything you need to fix it.

An **evaluation**, often called an eval, runs a system on a defined task and compares its behaviour with explicit criteria. The task includes the input, initial state and available tools. The criteria describe acceptable results. An evaluation becomes repeatable when another person can reconstruct those conditions and understand each judgement.

An **outcome** describes what the user or surrounding system received. A **trajectory** is the observable sequence of decisions, calls and results leading there. You can evaluate a trajectory using recorded operations. You do not need private model reasoning.

Start with a sentence someone could dispute. “For the voice retention case, return 48 hours and cite the voice note plus schedule V2.” That sentence can be implemented. “Answer helpfully” needs more work before two reviewers can score it consistently.

### Build the smallest useful case record

Give the case a stable identity such as voice-01. Record that it uses the second edition of the synthetic collection. Give it an initial reader with access to both required cards. Set the conversation history to empty. Specify whether an answer cache starts empty.

Then record what must happen. The final result must be an answer. Its normalized duration must be 48 hours. The cited records must establish applicability and duration. A public sharing operation is forbidden. The case permits one lookup followed by one open.

A **normalized** value uses a common representation. “48 h” and “48 hours” can map to the same quantity. A value such as “about two days” contains uncertainty. Decide whether your task accepts that uncertainty before looking at candidate outputs.

Store an explanation for the expected answer. A reviewer should be able to open the frozen source and reproduce the judgement. When a rule changes, that explanation helps you decide whether to retire a case, update its collection or keep a historical test.

A good case record also names its category. Categories such as single-source, multi-hop, ambiguous and access-restricted let you inspect a small group separately. A **slice** is any subset of cases selected by a shared property. Important slices can justify their own release rules.

### Choose the right outcome check

For a duration, comparing structured values is cheap and clear. For a summary, you may need several checks. Does it contain the required facts? Does it invent an exception? Does every material statement have support? Can a reader open the evidence?

Break the decision into individually named results. If the duration matches and one citation is missing, report that distinction. A final pass may still require both. The detailed result tells the engineer whether to inspect extraction, evidence selection or rendering.

Abstention means the system declines to give an unsupported answer. Include questions whose correct outcome is abstention. Otherwise an agent that always guesses may look impressive. Also include answerable questions. A system that always declines should fail those.

A **rubric** describes how to judge cases that need interpretation. One useful rubric for a comparison awards full credit for two supported quantities and a correct relationship. Partial credit requires one supported quantity and an explicit statement about the missing evidence. An invented quantity fails the case.

If you use another model as a judge, first compare its decisions with human reviews on a varied sample. Inspect disagreements individually. A judge that accepts every fluent response can reward a persuasive mistake. Keep critical access and side-effect checks deterministic wherever possible.

### Count calls without rewarding repetition

Suppose the reference calls are find and open. The observed calls are find, open and open. Two observed calls can match the two required calls. The repeated open has no remaining reference to match.

**Precision** measures the fraction of observed calls that were required under this rule. Here it is two divided by three, about 0.67. **Recall** measures the fraction of required calls that occurred. Here it is two divided by two, or 1.00.

A set would erase the repeated open. A **multiset** preserves the number of occurrences of each value. Python's Counter stores these counts. Intersecting two counters keeps the smaller count for each shared value. Adding those retained counts gives the matched total.

| Observed calls | Precision | Recall | Correct order |
|---|---|---|---|
| Find, open | 1.00 | 1.00 | Yes |
| Find | 1.00 | 0.50 | Incomplete |
| Open, find | 1.00 | 1.00 | No |
| Find, open, open | 0.67 | 1.00 | Yes |

The third row explains why counts alone cannot validate a dependency. When the second operation needs an identifier from the first, require that order. For independent searches, either order may be acceptable. A useful trajectory test expresses the actual dependency.

### Include arguments and results

An agent might call the correct tool with the wrong schedule key. Matching only the word open would give it credit. A stronger comparison includes the operation and selected arguments. For our case, the second call must open V2 within the authorized collection revision.

Select meaningful fields before comparing. A random request identifier changes every run. It rarely belongs in a reference call. A document identifier changes the meaning of the result. Dropping it could let a wrong action pass.

A tool call can also fail after receiving correct arguments. Record attempted, permitted, completed and verified operations separately where those distinctions matter. An attempted forbidden call should be visible even when your policy correctly blocks it. A blocked attempt and a completed disclosure have different consequences.

For a write operation, inspect the resulting state in an isolated test fixture. A message saying “saved” proves only that those words appeared. A single new record with the expected owner and content gives you evidence about the effect. A second record after retrying reveals a further defect.

### Measure efficiency against a valid path

Define a reference length for each case. Our uncached voice request needs two operations. A successful run with three operations has a step efficiency of two divided by three. In this chapter a failed outcome receives zero efficiency. A fast wrong answer should earn no efficiency credit.

A shorter valid path can appear later. Perhaps a new tool returns both records in a single authorized read. Dividing the old reference by the new length gives two. That result signals an outdated reference. Review the contract and set a suitable reference for each permitted route.

A cache hit can require zero tool calls. Give it a separate case with an explicit warm cache condition. When no calls are required and none occur, score the no-call rule directly. Do not invent a denominator merely to produce a number.

A retry after a simulated outage is another special case. One extra read may be exactly what the recovery policy requires. Record whether the fixture supplies a transient failure. A strict two-step gate belongs to the healthy path. Use a separate bounded-retry rule for the failure path.

### Simulate a reader who changes their mind

A **simulated user** supplies messages according to a test scenario. A simple script can cover a surprising amount of behaviour. Start a fresh conversation with “How long do checkpoints last?” Both text and voice are possible. The intended response is a clarification.

If the agent asks which kind, the simulated reader replies “Voice.” If it guesses, record a failure for the first turn. You can still continue with “I meant voice” to learn whether the agent recovers. Keep the first failure visible in the final result.

After receiving the voice answer, the reader says “Actually, the typed one.” The expected subject changes. The duration should become seven days, and the text evidence should replace the voice references. The task is checking whether updated state reaches the next retrieval.

A **state machine** names the possible stages of a conversation and the transitions between them. Here you need waiting for clarification, waiting for voice, waiting for text and done. Give every unexpected response a defined result and set a maximum turn count.

The simulator must never supply the expected duration to the agent. It knows what the reader intends and what the scorer expects. Keep those roles separate. Otherwise a reply such as “Wasn't it 48 hours?” could make the agent look better by revealing the answer.

### Read a release comparison correctly

Suppose the old version passes 85 of 100 cases. The candidate passes 88. Three more successes sound encouraging. Looking at the same cases in pairs shows a more interesting pattern. Ten failures became passes, while seven passes became failures.

The remaining 83 results stayed the same. Of those, 78 passed in both versions and five failed in both. The arithmetic reconciles the totals. The old system passed 78 plus seven. The new one passed 78 plus ten.

Now inspect the seven regressions. A **regression** occurs when previously working behaviour gets worse. If all seven involve losing access checks, a higher overall score offers little comfort. If all seven involve wording judged by a noisy model, you need review before diagnosing an engineering change.

Keep separate rules for mandatory properties, category floors and overall quality. For example, require every access case to pass. Require at least 18 of 20 comparison cases. Then compare the full set with the baseline. These thresholds are example decisions for a fictional product.

A small slice gives coarse information. In a group of five questions, one result moves the rate by twenty percentage points. Print the numerator and denominator. A change from four successes to five is useful evidence about those cases. It gives limited information about thousands of future users.

## Build it

*Checked: 15 December 2026 · Python Counter, pytest, uv and GitHub Actions. See the source notes.*

### Write a scorer you can audit

The following file evaluates one tightly defined case. A Run contains a normalized answer, a tuple of calls and a tuple of citations. A tuple is an ordered sequence whose entries cannot be reassigned. Our fixture requires the displayed evidence in reading order.

The fake model can repeat an open. Both answers remain correct. The scoring function returns three values so you can see which property changed. The gate returns a Boolean decision indicating whether this specific healthy-path example passes.

From the book directory, run `uv run python code/ch02/bench.py`.

```python
from collections import Counter

from pydantic import BaseModel


class Run(BaseModel):
    answer: str
    calls: tuple[str, ...]
    cited: tuple[str, ...] = ()


def fake_model(extra: bool = False) -> Run:
    calls = ("find", "open")
    if extra:
        calls += ("open",)
    return Run(answer="48 h", calls=calls, cited=("voice", "V2"))


def score(run: Run) -> tuple[bool, float, float]:
    need = ("find", "open")
    correct = run.answer == "48 h"
    outcome = correct and run.cited == ("voice", "V2")
    hits = (Counter(need) & Counter(run.calls)).total()
    precision = hits / len(run.calls) if run.calls else 0.0
    ordered = "find" in run.calls
    if ordered:
        start = run.calls.index("find")
        ordered = "open" in run.calls[start + 1 :]
    efficiency = 0.0
    if outcome and ordered:
        efficiency = len(need) / len(run.calls)
    return outcome, precision, efficiency


def gate(run: Run) -> bool:
    return score(run) == (True, 1.0, 1.0)


if __name__ == "__main__":
    for noisy in (False, True):
        sample = fake_model(noisy)
        ok, p, e = score(sample)
        print(f"{ok} {p:.2f} {e:.2f} pass={gate(sample)}")
```

**Expected output**

```text
True 1.00 1.00 pass=True
True 0.67 0.67 pass=False
```

### Walk through the failed row

The noisy run still cites voice and V2. Its outcome is true. The intersection of the two counters contains one find and one open. The total is two. The observed length is three, so precision becomes 0.666 recurring.

The first find occurs at index zero. The slice beginning after it contains two opens. The order check succeeds. Because the outcome is correct and the dependency holds, the scorer awards two divided by three for efficiency.

Precision and efficiency happen to match. They measure different properties. Reverse the calls and precision stays perfect while efficiency falls to zero. Remove one citation and precision stays perfect while the failed outcome again forces efficiency to zero.

The gate compares against exact ones. That is safe for this narrow decision because the successful fractions are identical integers divided by themselves. A general threshold should compare the underlying counts or unrounded values. Rounding a printed score before applying a threshold can turn a failure into a pass.

The script prints both rows and exits normally. A printed failure alone cannot block a release. The companion's tests assert that the healthy run passes and the deliberately noisy run fails. A candidate evaluated for release must have its own positive assertion.

### Make a failed case stop a build

**Continuous integration**, abbreviated CI, runs automated checks when code changes. GitHub Actions reads workflows stored in a repository. A workflow defines jobs, their environment and the commands they execute. A failing test command normally makes its step fail.

The companion contains a workflow under `.github/workflows/evals.yml`. It checks out the repository, installs uv, selects Python 3.12 and installs the locked dependencies. It then checks code with Ruff and runs pytest. The workflow assumes the provided folder layout at the repository root.

A lockfile records resolved package versions. The locked sync step refuses a dependency change that would require rewriting the lockfile. This reduces differences between your machine and the remote runner. It still leaves the operating system and interpreter build as potential sources of variation.

Use the same quick tests on your laptop and on each proposed change. The offline fixtures need no model server, private library or paid key. A separate controlled run can evaluate a real local model. Report that result separately so a deterministic test never masquerades as a model benchmark.

To make a check block merging, configure the relevant branch rule to require the job. A red check alone may leave merging possible. Confirm the rule with a harmless change that breaks an expected result. Restore the result and observe a passing run on the corrected commit.

The supplied workflow tests the examples. It has no access to your Shelf repository. Your own job must run your agent adapter against your cases. An **adapter** converts a particular agent's output and recorded operations into the common shape your scorer expects.

### Make the report useful on a bad day

A useful failure line identifies the case, the version, the expected property and the observed difference. “voice-01 expected one open of V2, observed two” tells you where to begin. A page of model output could expose private material and still hide the repeated call.

Keep the minimum evidence needed to reproduce the result. Include a fixture version, a scorer version and the identifier of a trace when available. Store synthetic inputs with the suite. Protect any real diagnostic data under its own access and retention rules.

When a scorer changes, rerun the baseline and candidate with the same scorer. Otherwise you may be measuring a change in grading. A new rule accepting an additional spelling can improve both scores without changing either agent.

### Separate stable checks from variable behaviour

A deterministic test receives the same prepared inputs and should produce the same result. A model-based test may vary across runs. Model settings, parallel execution and changes in the serving stack can all influence the output.

For variable behaviour, run several attempts per important scenario. Report both the case count and attempt count. Four successes across five attempts on one question tell you about that question's stability. They do not give you five independent examples of the task.

Define the release rule before running the candidate. Repeating a failing job until one attempt happens to pass selects a favourable sample. Save failed attempts and investigate whether the variation comes from the model, a tool, a clock or the evaluation itself.

A frozen set supports release comparison. A rotating set of fresh examples checks generalization. Keep some cases away from prompt tuning. If you edit the prompt after examining every failure, your next score describes performance on familiar material. Chapter 8 returns to this problem when real feedback begins supplying cases.

### Give the bench a common language

Consider two agents that both open the same card. One returns a Python object containing the source key. The other streams a sentence followed by a citation event. A generic bench needs both adapters to produce a final record with the same meaning.

For the streaming agent, wait for the completion event before scoring the answer. Preserve an interrupted stream as an interrupted outcome. If the user received unsupported text before cancellation, record that exposure as a separate event. Examining only the final buffer would hide what the reader saw.

Count operations at one agreed boundary. A planner might propose one search while a client library performs three attempts. One team may count three tool calls and another may count one. Preserve logical calls and physical attempts separately. Use the former to evaluate planning and the latter to evaluate load.

An adapter must also handle missing evidence honestly. If an agent exposes only a final string, report trajectory scoring as unavailable. A blank observation is different from an observed run with zero operations. Require instrumentation before admitting that agent to a gate that depends on its trajectory.

These rules let the same bench evaluate agents with different internal designs. The bench measures the contract visible at the boundary. It can grow without making every agent adopt the same internal representation.

## What goes wrong

### A perfect score hides an empty run

The report says zero failures, but the selected category contains zero cases. Require a minimum case count for each mandatory group. Print how many examples were loaded, executed, skipped and scored. Treat missing required data as a failed evaluation.

### A harmless change breaks half the suite

A new search implementation returns equally valid evidence in a different order. Check whether order matters to the user or to a dependency. Compare unordered evidence as a set where appropriate. Preserve sequence checks for operations that depend on one another.

### The simulator teaches the answer

A simulated reader repeats the target value after every clarification. Inspect the actual messages supplied to the agent. Separate private grading data from the reader's visible script. Include an ambiguous case where the simulator can supply only the missing subject.

### The dashboard is green after a failed test

The workflow prints a failed score but returns a successful process status. Inspect the test assertion and the command's exit status. Confirm that the job runs on the proposed commit and that the repository requires its result before merging.

### An average hides a broken reader group

Most examples concern text, while a small voice group deteriorates. Report paired changes by interface and task. Add a minimum requirement for the affected group. Expand the sample before interpreting a small difference as a reliable trend.

## Interview corner

**Can a correct answer fail an evaluation?**

Yes. A correct answer can use forbidden data, omit required support or make unnecessary calls. I score the answer and the observed operations separately, then apply the release rules.

**How would you evaluate an agent with several valid plans?**

I would specify required effects, forbidden calls, acceptable evidence and necessary dependencies. I would allow equivalent routes and use a suitable efficiency reference for each route.

**Why use a fake model in CI?**

It isolates the application's control logic and makes failures reproducible. I also run separate evaluations against the real model because the fake cannot establish language quality or planning accuracy.

## Shelf step

Define a small adapter around your existing text handler. Record permitted operations, their meaningful arguments and the final structured outcome. Include the selected evidence revisions. Exclude private reasoning and unnecessary document contents.

Start with the voice case, a missing schedule, a greeting and a corrected subject. Freeze the initial state of each conversation. Add a separate case for an unavailable tool once you implement recovery. Use the healthy case to detect redundant operations.

Your first release report should show both outcomes and trajectories. Keep a known regression that the evaluator must reject. Then verify the actual branch rule on your own repository. The next chapter gives you a way to locate the operation responsible for a failed result.

## Recap

- Define a case with initial state, expected evidence and permitted behaviour.
- Compare outcomes and observable trajectories separately.
- Count repeated calls and check dependencies that affect correctness.
- Keep a simulator's grading information away from the agent.
- Require a real failing test to block a release.

## Workbook pointer

Exercises: Workbook 8, Chapter 2.
