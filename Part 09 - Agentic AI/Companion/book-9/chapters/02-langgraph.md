# 2. LangGraph

## What you will build

A reader previews a flashcard on a phone and decides to approve it after class. You will build a LangGraph workflow that drafts a card, pauses for review and resumes with a decision. You will see what runs twice, what survives a pause and how to compare the graph with your existing Shelf agent. The example keeps the final deck untouched while you inspect its behaviour.

## Java bridge

> Imagine a Java enum with DRAFTED, WAITING and READY values. A switch decides which method runs for each value. Now imagine a coordinator that saves the current fields and the next method between calls. LangGraph gives you a way to describe that coordination. You still decide which transitions are legitimate and which fields belong in storage.

## Concepts

### A day is a long function call

When the preview appears, the reader might tap immediately. They might close the app. They might return on another device after you deploy a new version. Waiting inside an ordinary request ties the lifetime of useful work to the lifetime of a connection.

One solution breaks the job into short pieces. Each piece receives explicit information, performs a bounded action and returns an update. Between pieces, a coordinator can record progress. When the person returns, a new request continues from a known position.

A **graph** describes possible movement between operations. A **node** performs work. An **edge** identifies a possible next destination. **State** holds the information that passes between operations. A graph is especially helpful when several paths can pause, branch or rejoin.

Think of a card that requires a source. When retrieval finds an approved passage, drafting becomes possible. When no passage qualifies, the run should finish without offering a card. Making that choice explicit lets you test both paths without involving a reviewer.

The graph describes possible executions. A **trace** records one actual execution. A drawing with ten possible branches tells you very little about which branch consumed yesterday's budget. The trace should name the branch and the observations that justified it.

### How much LangChain do you need?

LangGraph can run ordinary Python functions. For this chapter you need its graph builder, state updates, persistence and control signals. A separate chat model abstraction becomes useful when you want to exchange messages with different model clients.

A **message** carries a role and content. A human message holds a request. An assistant message can contain generated text or a proposed tool call. A tool message brings a result back to the conversation and associates it with the relevant call.

LangChain provides message classes, model interfaces and tools for these interactions. An object with an invoke method can expose one input-to-output operation. Streaming variants can deliver pieces while work proceeds. The graph can coordinate such objects beside ordinary Python functions.

You can also keep your existing client from Part 3. The node receives the input it needs and translates your client's response into state fields. This approach lets you keep the current timeout policy, fake clients and accounting.

Resist the temptation to make a conversation transcript the only state. A transcript might contain an early suggestion, a correction and a rejection. Recovering the final decision by asking a model to reread those messages adds cost and ambiguity.

Use an explicit field for the approved revision. Use another for the pending action. Keep messages when the interaction needs conversational context. That gives you both a readable history and a direct way to answer operational questions.

### Design state from the next decision

Start at the end. The last step must decide whether to offer a save. It needs an approval outcome. The reviewer needs to see the actual draft. The drafting step needs an authorised passage. These dependencies suggest a small state structure.

In our teaching graph the fields are passage, draft, allowed and result. A fresh call supplies only the passage. Later nodes add the remaining fields. A missing approval should lead to a held result, even when a previous step skipped review.

A **TypedDict** describes expected dictionary keys and value types to Python tools. It does not perform full runtime validation. The total setting lets us express a dictionary whose later keys may be absent. Reading a missing required value can still raise an exception.

Validate untrusted input before constructing the initial state. A Pydantic model can reject an empty identifier, a malformed request or a proposed approval from an unauthorised field. Only your application should supply trusted identity and scope.

A small teaching graph can carry the passage directly. A larger system might store a reference and a content digest. A **digest** is a short value computed from bytes that helps detect changes. The node loads the permitted passage and verifies its version when it needs the text.

References reduce copied data. They also introduce a recovery question. What happens if the source changes or disappears during review? A safe design can expire the old preview and request a fresh one. A different product might keep authorised versioned snapshots for a limited period.

### Updates and reducers

A node can return just the fields it changes. A draft node returns a new draft. It does not need to copy every previous field into its response. The graph combines this update with existing state using the rules for each field.

A **reducer** defines how an existing value and a new update combine. Replacement works well for one writer setting a current status. Addition works for independent counts under carefully defined conditions. Appending can collect observations from several branches.

Imagine two searches, one for voice rules and one for reading rules. Both return a field called evidence. If both write in the same execution step, a single replacement rule leaves a conflict. In LangGraph, concurrent updates to an ordinary single-value field can raise an error.

You might use separate fields and join them later. This is easy to inspect when you know the two branches. Another option uses a reducer to accumulate evidence records. Then you must specify how to handle repeated identities and ordering.

Consider three records with identifiers V2, T2 and V2. Concatenation produces three entries. Counting entries now exaggerates the number of independent sources. Deduplicate using a stable record identity that includes the version when revisions matter.

If two branches return different contents for the same identifier and revision, silently choosing the last one hides a data problem. Preserve the conflict and stop the decision until the source can be resolved.

A useful reducer behaves consistently when work is grouped differently. Addition of whole numbers has this property. A calculation that averages two averages usually fails unless you also carry their counts. The underlying mathematics shows up quickly in parallel workflows.

### What happens in one graph step?

A **superstep** is a round in which the runtime schedules active nodes and combines their resulting updates before the next round. Nodes running in parallel should not rely on seeing each other's intermediate changes.

Imagine that retrieval and permission checking run in parallel. The retrieval node reads sensitive text before the check has finished. Even if the next node later refuses to display it, the text may already be present in intermediate state.

Order work according to real dependencies. Complete the required access check before reading a protected passage. Parallelise independent searches only within that permitted scope. Joining the results afterward cannot undo an earlier unauthorised read.

Conditional edges let a function select a destination from state. Return a small, named outcome such as review or skip. Map that outcome to a node explicitly. This keeps implementation names separate from the reason for choosing a route.

A normal edge and a conditional edge can both schedule work. Adding a normal edge as a supposed fallback can therefore trigger an unintended second path. Choose one routing pattern for a decision unless you deliberately want several destinations.

Loops need an exit that depends on progress. A new retrieval attempt should consume a budget and change the query or evidence. A run with the same insufficient input and the same plan should finish with an explanation.

### Checkpoints and threads

A **checkpoint** records graph state and execution information at a point from which work can continue. A **checkpointer** provides the storage operations the runtime uses. A **thread identifier** groups a sequence of related checkpoints.

A graph thread is a logical identity. It has no necessary relationship to a Java thread or a Python operating-system thread. A later request can continue the same graph thread on a different worker if both can reach compatible persistence.

For this chapter an in-memory saver keeps checkpoints inside the running program. Close the process and its memory disappears. That makes the example convenient for tests and unsuitable for promising that tomorrow's review will survive a restart.

A persistent database-backed saver changes that failure boundary. It also introduces schema management, credentials, backup policy and access control. The database must be reachable by the worker handling the continuation. Storage compatibility matters across releases.

Treat the thread identifier as a lookup key. An authenticated application must still check that the current person can act on the relevant draft. Guessing or possessing a key should never grant access by itself.

Use a new identity for an independent draft in this demonstration. If you reuse a thread, earlier state may remain available. An old allowed value could affect a new path that skipped review. In a continuing conversation, explicitly clear approval fields whenever a new revision begins.

### Interrupts change what a return means

An **interrupt** pauses execution and surfaces a payload to the caller. The application can display that payload to a reviewer. When a decision arrives, it supplies a resume command on the same thread.

The most important detail is easy to miss. The interrupted node begins again from its start. The runtime supplies the resume value when execution reaches the matching interrupt. Statements before that point can therefore run more than once.

Suppose the review function sends an email, prepares the preview and then interrupts. Resuming the review can send another email. A test that counts only saved cards will miss the duplicate notification.

Put work with external effects in a separate operation with its own stable identity. Keep the code before the interrupt simple and repeatable. A calculation that formats a stored preview is usually fine. Generating a new random draft at that point can change what the person approves.

Avoid catching the interrupt inside a broad exception handler. The runtime uses a control signal to pause the node. A handler that treats the signal as an ordinary model error can prevent the pause from reaching the coordinator.

If a node performs several interrupts, their order matters during replay. A condition that changes between the original call and resumption can move a response to the wrong question. Small nodes with one clear decision are easier to reason about.

### Three views of the same run

A stream can report changes made by each node. It can report full state values. With compatible model calls, it can also expose message fragments. Each view answers a different question.

A support engineer might need the last completed operation. A developer diagnosing a merge might need the state before and after it. A reader wants a clear indication that a draft is ready for review.

| View | Useful question | Exposure risk |
|---|---|---|
| Updates | Which node changed data? | Raw partial fields |
| Values | What is the state now? | Accumulated content |
| Messages | What text is arriving? | Unchecked fragments |
| App events | What may the reader see? | Incorrect mapping |

A partial JSON object can later become invalid. A model can revise a claim near the end of a sentence. Keep draft progress separate from verified results. A public stream can say that a draft is being checked while validation finishes.

**Checked: 15 December 2026.** See the [graph API](https://docs.langchain.com/oss/python/langgraph/graph-api), [interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) and [streaming guide](https://docs.langchain.com/oss/python/langgraph/streaming). The listing uses the update dictionaries returned by the pinned companion version.

## Build it

### Read the whole path once

The first node converts a supplied passage into a fixed-format draft. Its name in the graph differs from the field it writes. The router sends a nonempty draft to review. An empty result goes directly to the finish node.

The program prints only the keys of updates. This keeps the output small and avoids displaying the draft as part of an operational trace. In a real application you would extract the preview separately for the authorised reviewer.

**Chapter 2 · review.py**

~~~python
from typing import Any, TypedDict

from langgraph.checkpoint.memory import (
    InMemorySaver,
)
from langgraph.graph import (
    END,
    START,
    StateGraph,
)
from langgraph.types import Command, interrupt


class State(TypedDict, total=False):
    passage: str
    draft: str
    allowed: bool
    result: str


def fake(text: str) -> str:
    return (
        f"Voice lifetime? | {text}"
        if text
        else ""
    )


def draft(s: State) -> State:
    return {"draft": fake(s["passage"])}


def choose(s: State) -> str:
    return "review" if s["draft"] else "skip"


def review(s: State) -> State:
    reply = interrupt({"preview": s["draft"]})
    return {"allowed": reply is True}


def finish(s: State) -> State:
    return {
        "result": "ready"
        if s.get("allowed")
        else "held"
    }


def build() -> Any:
    g = StateGraph(State)
    g.add_node("draft_card", draft)
    g.add_node("review", review)
    g.add_node("finish", finish)
    g.add_edge(START, "draft_card")
    g.add_conditional_edges(
        "draft_card",
        choose,
        {"review": "review", "skip": "finish"},
    )
    g.add_edge("review", "finish")
    g.add_edge("finish", END)
    return g.compile(
        checkpointer=InMemorySaver()
    )


if __name__ == "__main__":
    graph = build()
    cfg = {
        "configurable": {"thread_id": "demo-17"}
    }
    start = {"passage": "48 hours [V2]"}
    for update in graph.stream(
        start, cfg, stream_mode="updates"
    ):
        print(next(iter(update)))
    done = graph.invoke(
        Command(resume=True), cfg
    )
    print(done["result"])
~~~

**Expected output**

~~~text
draft_card
__interrupt__
ready
~~~

### Walk through the pause

The builder receives the state description. The start marker supplies the first destination. The conditional mapping has two possible exits. The final edge leads to the end marker, which closes the current execution path.

Compilation creates an executable graph. The saver belongs to that compiled graph in this example. Creating a fresh saver before the resume call would discard the very information needed to continue.

The first streamed update reports that drafting has completed. The next carries an interruption. The loop ends with work still pending. A stream ending therefore tells you that no more events are arriving on that call. It does not necessarily mean the business process has finished.

The resume command carries a Boolean value. The review node starts again. The interrupt now returns the supplied value. A strict identity check accepts only the Boolean true. The string false is nonempty in Python and would pass an ordinary truthiness check.

The finish node produces ready for approval and held otherwise. A result of ready represents permission to proceed within this tiny example. It does not insert a database row. Keeping that distinction visible prevents the program from claiming a save it never made.

### Trace the paths that produce no card

An empty passage produces an empty draft. The router chooses skip. The finish node finds no positive approval on a fresh thread and returns held. No interrupt occurs. A client waiting unconditionally for an approval event would hang or display an irrelevant screen.

A rejection follows a different route. The draft exists. Review pauses. The later resume carries false. The finish node returns held again. These two cases share an outcome but have different histories.

Your real application may need distinct reason codes. A missing source can suggest choosing a different passage. A rejected draft should respect the reader's decision. One word on a demonstration screen can hide important product differences.

The tests in the companion preserve those distinctions by checking for the interruption as well as the result. That is a useful example of testing a path alongside its final answer.

### From one node to the research agent

Now put the lesson back into Shelf. The existing agent accepts a question about spoken lessons. It resolves the voice record, follows its link to V2 and produces an answer citing both records. A typed schedule is present as a plausible distraction.

Begin with a graph entry node that receives an already authenticated request and a bounded budget. Resolve the reader's mode through your existing decision function. A greeting can exit early. An ambiguous question can request clarification before any retrieval.

For a factual question, call the same permitted search interface used by the hand-built version. Preserve the chosen record identifier, its revision and its outgoing reference. A separate resolution node follows that reference within the same authorised collection.

When the reference is missing, terminate with an explicit evidence gap. When the reference resolves, verify that the schedule applies to the original mode. Supply both identifiers to the citation formatter. The model should have no responsibility for inventing storage keys.

A request for a flashcard adds a branch after the evidence check. It passes the verified extract to the drafting component. A reviewer sees the question, answer and source together. An ordinary factual answer can finish without entering this branch.

The graph changes how these functions connect. Keeping their implementation stable makes behavioural differences easier to attribute. Replacing search, model, prompt and orchestration together would give you four possible explanations for every changed result.

### A review that survives a deployment

Imagine a review started on Monday under schedule revision 12. On Tuesday the schedule changes to revision 13. The reader opens the old preview and taps Approve. The application can still locate the right graph thread.

Before resuming, verify the reader's access and the pending draft identity. Compare the reviewed revision with the current revision. Under a current-only policy, mark the old review expired. Generate a replacement preview and require a fresh decision.

There is still a race between checking the revision and writing the card. Another update may occur during that interval. Put the decisive version check beside the final write, using a transaction or conditional write supported by your store.

A **conditional write** succeeds only when an expected condition still holds. A common example updates a row only if its version matches the version read earlier. Zero matching rows tells you that another operation changed the situation.

Two approval requests can also arrive together. Claim the pending action atomically or rely on a unique operation record with a defined conflict response. A second worker must be able to discover the completed result without repeating the effect.

If the graph reports ready and the store remains unavailable, tell the reader that saving is pending. If the store committed but the graph missed the response, reconcile the stored operation before trying again. These histories deserve different messages.

### Compare against the hand-built run

Run both implementations against the same synthetic question and fixed search results. Compare the final statement, source set, refusal reason, model call count and proposed action. The graph may contain more internal steps. Equal node counts would be a poor definition of equivalence.

Consider a graph that returns the correct answer with only the V2 citation. The statement is true. The missing voice record removes the evidence connecting the question to that schedule. Your citation requirement should catch the loss.

Then simulate a missing V2 record. A graph that falls back to T2 has preserved availability by sacrificing correctness. The desired comparison should treat a clear evidence gap as the successful outcome.

Finally pause after drafting and reject the preview. Both implementations should finish without a save. Repeat approval after a simulated lost response. Check the operation record as well as the displayed result. These paths reveal whether the new runtime changed the meaning of success.

## What goes wrong

### Approval starts a new draft

The client sends fresh input after a pause. The graph follows its entry path again. Use a resume command with the original thread and saver. Verify that the incoming decision names the pending revision.

### The notification appears twice

The notification occurred before an interrupt inside the replayed node. Move delivery into an independently tracked action. Record its identity before allowing another attempt to deliver the same event.

### A cancelled draft becomes ready

An earlier approval survived in a reused thread. Give independent drafts separate identities. Clear revision-specific state when a new draft enters a continuing workflow. Test an approved run followed by an empty passage.

### Parallel search loses a source

Several branches write the same field without an appropriate merge rule. Give them separate destinations or define an explicit reducer. Check duplicate identities, changed versions and arrival order with controlled fixtures.

### The preview disappears after restart

An in-memory saver belonged to the previous process. Use a persistent saver for real waiting periods. Rehearse restart and resume with the actual deployment topology before promising durable reviews.

## Interview corner

**What distinction matters most when resuming an interrupt?**

The interrupted node starts from its beginning. Code before the interrupt must be safe to repeat. I keep the reviewed draft stable across that replay.

**When would you use a reducer?**

I use one when updates must combine under a defined rule. For evidence, I specify record identity, version conflicts and ordering before choosing the merge operation.

**Why can a correct graph still save a duplicate card?**

A database commit and a graph checkpoint can succeed independently. I give the store a stable operation identity and reconcile its result when the graph resumes.

## Shelf step

Place the graph beside the hand-built path behind one application interface. Keep the entry contract, search scope and citation requirements identical. Give the experimental path its own checkpoint namespace.

Record one successful answer, one missing reference, one rejected draft and one interrupted save as comparison histories. For the save case, use an isolated test store that records committed identities. Preserve the traces with your evaluation results.

A graph earns a place in Shelf when it makes the long review path easier to operate without changing the evidence rules. A simple single-call task deserves a separate decision. That is the comparison you will make next.

## Recap

- Model the information needed by each future decision.
- Use conditional routes for named outcomes and explicit merges for parallel updates.
- Expect an interrupted node to restart when work resumes.
- Connect a review to its owner, draft and source revision.
- Compare business outcomes and effects across both implementations.

## Workbook pointer

Exercises: Workbook 9, Chapter 2.
