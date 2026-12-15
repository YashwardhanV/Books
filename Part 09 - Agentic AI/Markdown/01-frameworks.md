# 1. What a framework buys you

## What you will build

A reader asks Shelf to turn a voice lesson into a flashcard. The preview looks right. After a network interruption, the reader finds two copies in the deck. You will trace the duplicate across a library boundary, build a small routing adapter and decide which responsibilities a framework can safely take over. These decisions matter most when you inherit a service that already works.

## Java bridge

> Think about the first time a Spring method ran inside a transaction. You wrote an ordinary method. Another object decided when to begin work, commit or roll back. Calling the method through a different path could change the result. The useful question was always who called your code and which guarantees applied at that moment.

## Concepts

### The second copy

At 09:10 a reader asks for one card about spoken lessons. At 09:11 the reader presses Save. The screen shows a spinner and then a green tick. Later the deck contains two identical questions.

The team has just replaced its orchestration code. **Orchestration** means deciding which operation runs next, with what information and under which conditions. A developer points out that the new system produced only one model request. Another opens the database and shows two successful inserts. Both observations can be true.

Here is one possible history. The application sent a write. The database committed it. The response disappeared before the application recorded success. An outer component saw a timeout and ran the last operation again. The second write also succeeded.

The model could have produced a beautiful answer. The storage system could have honoured every request. The failure lives in the agreement between components. You need to know where one attempt ends and who can start another.

Now imagine a second history. A reader double-tapped Save. The interface created two request identifiers. Each request ran exactly once. This history produces the same visible defect and needs a different repair. Before you change a retry setting, recover the identities behind both inserts.

A **framework** supplies a structure for your program and runs parts of your code within it. A library can also supply useful functions that you call directly. Many products do both. The interesting boundary appears when another component decides when to call you again.

### Count the decisions you hand over

Consider a small Python function that reads a paragraph and creates a card. You choose its arguments. You decide where exceptions go. You can place a breakpoint before the return statement and inspect the complete result. A colleague can follow the call from a single editor window.

Then a reader asks to review the card tomorrow. A request can finish in seconds. A review can take a day. Keeping a Python process alive through that gap creates a fragile dependency on the same machine, process and deployment.

You could save a draft row, return its identifier and handle approval through a second endpoint. For one review screen, this can be an excellent design. It uses a database you already operate and gives the application explicit control over every transition.

Next you add a second reviewer for shared decks. A rejected card can return for editing. A changed passage invalidates approval. Some routes finish immediately. Others wait twice. You now need a precise record of progress across several possible paths.

A graph runtime can record where work stopped, persist intermediate results and continue from a named point. A **runtime** is the software that actually executes the structure you describe. Its value depends on how many difficult decisions it handles correctly for your workload.

Write down the decisions before looking at a product page. Who owns the next step? Who decides that a failure deserves another attempt? Who records progress? Who verifies that a reader may save this version? Which record decides whether the card exists?

The last two decisions depend on Shelf's rules. A framework can provide a place to call them. You still have to define them. That small distinction keeps business decisions visible during an upgrade.

### An abstraction has a price

An **abstraction** lets you use a capability through a smaller set of concepts. A map hides the tree or hash table behind a lookup. A model client can hide connection management behind a call that returns a typed answer.

A good abstraction reduces the number of facts you need during ordinary work. During an unusual failure, you may have to recover those facts. Consider a model call that returns a proposed card. Did the provider receive one request or three? Did the client repair malformed JSON? Did the framework supply earlier conversation turns?

You might welcome all three behaviours in a chat assistant. In a controlled comparison between two models, hidden differences can spoil the experiment. In a service with a strict request budget, additional calls can exhaust the allowance before review begins.

Suppose the outer loop permits three attempts. The model client permits two attempts per call. A validation layer permits one repair after each first generation. If every layer takes its full allowance, you can reach twelve requests. The multiplication follows the nesting of loops.

Twelve is an upper bound for that arrangement. A timeout before any response may bypass the validation loop. A well-formed first answer can end everything after one call. A useful trace records actual calls and the reason behind each additional attempt.

A common repair gives the transport one owner for transient connection failures. The application owns a separate, explicit policy for content repair. Both draw from one overall deadline and one shared call budget. The counting point must see every outbound attempt.

If a client cannot expose its internal attempts, disable them where possible or account for the worst case. Put the limitation in the design record. An estimate labelled as a bound is useful. A counter that silently misses calls can be worse than no counter.

### Separate the shape of a request from its meaning

A voice checkpoint survives for 48 hours under the fictional V2 schedule from Part 8. A typed reading checkpoint survives for seven days under T2. A question about a checkpoint without a mode needs clarification.

You could ask a model to choose a schedule identifier directly. That gives it access to the vocabulary of your storage system. You could instead ask it to choose between two known modes. A small mapping maintained in Python resolves the current schedule.

This mapping is an example of an **adapter**. It translates between the language used by an outside component and the language used by your application. You can replace the component while retaining the rest of your program's expectations.

The adapter can reject an unexpected field, enforce the allowed modes and distinguish malformed input from a network failure. It cannot establish whether the model chose the right mode. A perfectly valid typed result can still contradict a voice question.

That gives you two different tests. A contract test checks whether values can cross the boundary safely. A behavioural test checks whether the chosen value makes sense for the request. When the contract passes and behaviour fails, changing JSON parsing rarely helps.

Keep the original question available to the authorised component doing the comparison. Keep routine logs narrower. A case identifier, selected mode and outcome will often explain the decision without copying the reader's paragraph.

### What lock-in looks like on a Tuesday

**Lock-in** is the cost of changing a dependency once your system relies on its decisions or stored formats. Imports are easy to count. Persistent assumptions are harder to see.

A service can import a framework in one file and still depend heavily on it. Perhaps every existing draft is a serialized framework object. Perhaps the user interface interprets internal event names. Perhaps the support team looks up a framework thread to decide whether a save happened.

Replacing that file now requires a data migration, a client release and new procedures for support. The number of imports gave you a very incomplete estimate.

A different service might use the same framework in twenty places. It stores ordinary card records, exposes small application events and keeps a separate ledger of completed writes. Its pending workflows finish within minutes. It may be much easier to migrate.

The simplest way to estimate the cost is to describe a genuine exit. Imagine that the dependency receives no further updates. Which running jobs must finish under the old worker? Which data can you still read? Which user actions would fail if you removed the dependency?

For Shelf, a saved card should remain readable when the graph service is down. A pending approval can temporarily depend on a graph worker. A reader's ability to export previously saved cards deserves a stronger guarantee.

Here is a division of responsibilities for that design. Each row names the first place to look during a disagreement.

| Question | Owner | Evidence |
|---|---|---|
| Which step runs next? | Runtime | Saved position |
| May this reader act? | Application | Current access check |
| Which draft was approved? | Review service | Revision record |
| Did a write commit? | Card store | Unique operation row |
| What did the reader see? | Client | Display event |

These are design choices for one service. A small application could implement all five inside a single process. Distinct responsibilities still help when you need to reconcile two observations.

### Upgrades arrive in several forms

A **release note** describes changes between versions. A **migration guide** explains how callers can adjust. A **deprecation** signals that a supported feature is being phased out. A warning can appear long before an old call stops working.

Start with the version that actually ran. A project's dependency file might allow a range. The lockfile records a particular resolution of those requirements. Your deployment may contain an older build. Capture the interpreter, installed package versions and image or build identifier together.

Read each change through a concrete question. Does this affect an import we use, a default we rely on, a stored value or an error we catch? A new feature might require no work. A changed default can affect a path that has no visible code change.

For example, the LangGraph v1 migration guide describes the move from its prebuilt agent helper toward LangChain's agent factory. Our graph in Chapter 2 uses the lower-level graph builder. Rewriting it around a different factory would add work without addressing a dependency we actually use.

That conclusion applies to the direct call. Another package might still import the deprecated helper. Search the resolved environment and run the relevant tests. A warning trace often identifies a dependency you did not know was involved.

**Checked: 15 December 2026.** The [LangGraph migration guide](https://docs.langchain.com/oss/python/migrate/langgraph-v1) provides the example. The companion records specific teaching versions. A newer release can require a different decision.

### Treat old state as an input

Suppose you rename a graph step from review to approve. Fresh runs pass. Yesterday's pending drafts still point at review. The first person who returns after the release discovers the compatibility problem.

The old worker and the new worker share a database. Simply rolling back the new worker could expose records written in a newer format to an older reader. A rollback is a second compatibility problem.

One option keeps the old step name as an entry point while existing jobs finish. Another runs separate worker versions and directs each job to its original version. A third migrates stored records with a tested transformation. The right choice depends on how long jobs remain active.

Test the exact transition you expect. Start a synthetic draft under the old version. Pause it. Upgrade the code. Resume the draft. Compare the resulting card and storage history. Repeat the reverse direction if your rollback plan relies on it.

This rehearsal is more informative than a large collection of fresh-start tests. It forces each version to read a record produced by the other. A compatibility promise gains meaning when it names the state, writer, reader and expected outcome.

## Build it

### Start with a boundary you can inspect

Open the companion directory for Chapter 1. The following program is the entire routing example. Its fake model handles one familiar phrase and returns an invalid label for everything else. You can study error handling without depending on sampling.

A **callable** is an object that Python can invoke like a function. Here it accepts a string and returns a string. Passing it into the route function lets a test replace the component that would normally contact a model.

The literal type restricts the returned mode. Pydantic checks that restriction when parsing the raw response. The extra-field rule rejects unexpected additions. The fake contains no network access, so every run starts with the same evidence.

**Chapter 1 · boundary.py**

~~~python
from collections.abc import Callable
from typing import Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    ValidationError,
)


class Plan(BaseModel):
    model_config = ConfigDict(extra="forbid")
    track: Literal["voice", "typed"]


def fake(question: str) -> str:
    if "voice" in question:
        return '{"track":"voice"}'
    return '{"track":"unknown"}'


def route(
    text: str, call: Callable[[str], str]
) -> str:
    for attempt in (1, 2):
        try:
            raw = call(text)
        except TimeoutError:
            print("timeout", attempt)
            continue
        try:
            plan = Plan.model_validate_json(raw)
        except ValidationError:
            return "clarify"
        return {"voice": "V2", "typed": "T2"}[
            plan.track
        ]
    return "unavailable"


if __name__ == "__main__":
    print(route("voice checkpoint", fake))
    print(route("checkpoint", fake))
~~~

**Expected output**

~~~text
V2
clarify
~~~

### Follow a successful call

The first question contains the word voice. The fake produces a JSON document. Parsing creates a Plan whose track has an allowed value. Python looks up the corresponding schedule and returns its identifier.

Only the mapping knows the current identifier. If a future schedule becomes V3, the model can keep its existing vocabulary. You can release the mapping change with a new test for the effective date. Real schedules often require a date as well as a mode.

The second question lacks a mode. The fake emits an unknown value. Parsing raises a validation error. The adapter chooses clarification immediately. Sending the identical request again would spend an attempt without adding evidence.

This particular fake treats many reasonable phrases badly. It cannot recognise spoken, audio or mixed-language questions. That limitation is deliberate. A successful run establishes the handling of these two responses. It says little about language understanding.

### Follow a failed call into a dependency

Imagine that the timeout branch prints twice after a provider upgrade. Begin with the smallest reproduction. Supply a callable that raises a timeout on its first invocation and returns a valid document on its second. The chapter tests include this case.

Place a breakpoint on the line that calls the supplied function. Step into the call once. In the test, you enter a tiny Python function. With a real client you may enter a wrapper that gathers configuration before delegating to a transport.

A **stack frame** holds one active function's local values and its return location. Walk the frames until you find the component that chose to repeat work. Look for the attempt counter, timeout and exception type. Record their effective values without dumping complete request objects.

A debugger may normally skip installed libraries. Enable stepping into library code for this reproduction. Use your editor's definition lookup to locate the installed file. Compare that path with the interpreter selected for the project. Multiple virtual environments can make otherwise sound debugging feel mysterious.

Suppose the inner function catches a socket exception and raises a client-specific timeout. The outer handler only catches Python's built-in timeout. You now have a precise explanation for an error escaping the adapter. Add a translation at the client boundary and preserve the original cause.

Check the opposite failure too. A broad exception handler might translate invalid credentials, a programming error and a connection failure into the same retryable outcome. Narrow the translation to documented cases. An unexpected exception should remain visible to the calling service.

### Reconstruct the duplicate

Return to the two saved cards. Collect the logical request identifier, operation identifier, attempt number and committed row identifier for each observed write. Keep personal content outside this diagnostic record.

One logical request with two attempts and two rows points to a repeatable write without a stable deduplication key. Two logical requests with different operation identifiers suggest a user-interface or request-generation issue. Two display entries with one stored row point toward presentation.

An **idempotent operation** has the same intended effect when repeated with the same identity. A database uniqueness constraint can enforce one result per operation. It should cover the correct owner and action. Two readers may legitimately create identical cards.

Suppose you choose a hash of the question as the unique key. A reader revises the answer while preserving the question. The new card disappears because the old question already exists. A content hash answers a different question from an operation identifier.

Use the identifier of the intended save and bind it to the reviewed revision. Reusing the same identifier with changed content should produce a conflict. Repeating it with the same content should return the original result. A fresh intentional save receives a new identity.

A crash can still occur between a successful write and a recorded graph transition. On recovery the worker submits the same operation identity. The store can return the earlier result. That is how an application can tolerate repeated execution without making unreliable promises about the network.

### Decide whether to adopt

Estimate the work in units that matter to your team. In a fictional week, two developers spend six hours maintaining pause logic and three hours debugging custom retries. A framework trial saves five of those hours and adds two hours investigating unfamiliar traces.

That leaves three hours saved for the measured week. A twelve-hour migration would recover its effort in four similar weeks. The calculation assumes that the workload and savings repeat. A single unusual incident could invalidate that assumption.

The financial result is only one consideration. A framework might prevent a rare but serious loss of pending work. Alternatively, it might introduce an operational dependency that nobody can support. Write the specific benefit, its evidence and the condition that would reverse your choice.

For the routing adapter alone, plain Python wins easily. A two-day review process with several resumable branches deserves a graph trial. Chapter 2 examines that case while leaving the final storage decision in your hands.

## What goes wrong

### The trace ends at a wrapper

The error report says only that invocation failed. Inspect the chained exception and the first frame where the input became invalid. Reproduce that call with synthetic data. Preserve the original exception when translating it into an application error.

### An upgrade passes every new request

Returning readers fail while new readers succeed. Restore a pending synthetic record from the previous deployment. Compare step names, required fields and supported serializers. Keep a compatible worker available until you have a tested transition.

### Your call counter stays at one

The provider records several requests under the same logical operation. Move the counter closer to the transport. Record separate validation and transport attempts. Check the sum against a known sequence of failures before trusting the budget.

### The duplicate fix loses valid cards

Two readers can no longer save the same question. Examine the scope of the unique key. Bind deduplication to the intended action and owner. Test a genuine retry, a changed revision and two independent saves.

## Interview corner

**When does a framework earn its operational cost?**

When a repeated requirement such as durable review becomes cheaper or more reliable under measured conditions. I include debugging, deployment, pending state and migration costs in that comparison.

**How would you investigate a timeout hidden by a framework?**

I reproduce it at the smallest boundary, inspect the installed source and trace the exception through every retry owner. I compare effective deadlines with actual outbound attempts.

**How do you limit dependency lock-in?**

I keep durable business records and external events in application-owned formats. I rehearse reading an old pending record before changing the runtime.

## Shelf step

Keep the existing Shelf v6 path available. Identify the entry point that receives a question, the point where evidence becomes a draft and the final write. Give each a small, documented input and output.

Preserve the Part 8 case for the wrong seven-day answer. Add a record of the schedule chosen, the evidence identifiers and the final effect count. The graph trial will use the same observations.

For the first comparison, keep writes disabled on the experimental path. Let it produce a proposed action that you can inspect. Only one implementation should own a live save during a comparison.

Keep a short decision record beside the experiment. State why routing remains in Python, which problem justifies trying a graph and how you would remove it. That record gives the next chapter an actual question to answer.

## Recap

- Identify who calls your code and who can repeat a call.
- Separate valid structure from correct decisions.
- Count attempts at the boundary where they actually occur.
- Test upgrades with pending records from the previous version.
- Give repeated writes a stable identity and a durable result.

## Workbook pointer

Exercises: Workbook 9, Chapter 1.
