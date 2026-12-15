# 3. Lightweight options and the decision guide

## What you will build

A teammate wants to use the new graph for every model call. You will build the same flashcard task in plain Python, LangGraph and Pydantic AI. You will compare the code, inspect how invalid answers travel and choose an approach for three different workloads. A clear comparison helps you explain why two components in the same product can reasonably use different tools.

## Java bridge

> Think of three ways to read a row. You can use JDBC directly, a small mapper or an object persistence framework. Each can return the same Java record. Differences appear when a transaction fails, a relationship loads unexpectedly or a schema changes. Start your comparison with the same row and the same required behaviour.

## Concepts

### A decision small enough to measure

A paragraph says that a voice checkpoint lasts 48 hours. The output should contain a question on one side and an answer on the other. For now, the task ends when the program returns a typed card. It needs no database, approval or conversation.

The limited scope matters. A graph built for a two-day review has a natural advantage when recovery is the requirement. A helper built for one typed response has a natural advantage when the task ends at parsing. Mixing the two questions gives you a confused benchmark.

A **benchmark** is a defined workload with a repeatable measurement procedure. Start by naming the unit of work. Here it is one input string, one supplied fake response and one returned card. Every implementation receives the same text and is expected to produce the same values.

We will measure the amount of task-specific code. We will also inspect who owns validation, what you can see during a failure and which concepts would survive a replacement. None of those observations establishes real model quality or production latency.

A fair comparison includes the work you would have to do tomorrow. A three-line solution might leave error recovery entirely to the caller. A longer one might expose useful execution history. Write those differences down alongside the line count.

### What lightweight means here

A **lightweight agent library** in this comparison coordinates a model request, structured response and optional calls to functions. You can adopt that capability without first describing the entire application as a workflow.

Pydantic AI lets you describe the expected result using Python types. The library can translate the requested type into a model interaction and return a validated object. The exact exchange depends on the model and output mode you select.

Imagine a provider that accepts tool definitions. A tool definition describes a function and its expected arguments. A model can return a structured request to call that function. A library can use a similar mechanism to receive the fields of a final result.

Another provider supports a native structured output mode. You send a schema describing the object you want. The provider uses its supported constraints while generating the response. A third approach puts formatting instructions into the prompt and parses the resulting text.

These approaches can require different prompts, model capabilities and error recovery. Two clients receiving the same Python type can send quite different requests. Inspect the actual exchange before assuming that the resulting outputs are comparable.

A **schema** describes permitted structure and values. Our Card schema requires two strings and rejects additional fields. It accepts an empty string. It accepts a question whose answer is wrong. Those omissions are important when you interpret the test.

You can tighten shape checks by stripping whitespace, requiring a minimum length and limiting the maximum. You can require a known source identifier from another record. A model can still make an unsupported claim inside a perfectly valid sentence.

That leaves a useful division of labour. The library can check whether the message contains usable fields. Your application checks whether the source is authorised, the answer is supported and the question makes sense for revision.

### The hidden loop behind a typed result

Suppose the model returns a question but omits the answer. A validator identifies the missing field. The library may supply feedback and request another response, depending on its configuration. The second response includes both strings.

A caller sees one successful return. The provider processed two requests. The second request may contain the original passage, the failed response and the validation feedback. Its input can be longer than the first.

If you are measuring cost, record both calls. If you are measuring first-attempt success, preserve the initial failure. If you are measuring the user experience, include the repair delay. Each is a valid measurement of a different property.

For the small comparison we disable retries in the lightweight path. The fake produces a valid object on its first attempt. Later experiments can add repair deliberately and measure how many additional cards it saves.

A failure that requires new information deserves special care. If the source says only that a checkpoint expires, the missing duration cannot be supplied by repeating the request. A repair prompt that insists on a number can turn an honest omission into a fabricated answer.

Design a separate outcome for insufficient evidence. In an application with typed results, this could be another allowed result type carrying a reason. A blank answer and a genuine evidence gap should not look identical to downstream code.

### Dependencies that belong to a request

A **dependency** is a service or value that another component needs. A search tool might need a database handle, the current reader's scope and a remaining time budget. A model should have no authority to choose those values.

Many lightweight libraries support a context object supplied by the application. A tool reads trusted dependencies from that context and receives proposed arguments from the model. Keeping those sources distinct makes review easier.

Imagine that a model proposes a search phrase and a collection identifier. The application already knows the reader's permitted collections. The tool can restrict the requested collection to that set or refuse the operation. It should never expand access because the model supplied a plausible identifier.

For the flashcard task you need none of this machinery. The application supplies one approved extract. The model receives the extract and returns two fields. Adding a general search tool changes the task, cost and risks.

A helpful design question is whether the model needs to choose an action at all. A fixed sequence of retrieval, validation and formatting may be easier to test as ordinary functions. The model adds value where language understanding or generation is necessary.

### Three different kinds of control

Control over the input means knowing which text, schema and settings reach the model. A high-level helper may build part of that request for you. You can inspect the generated request or substitute a test model to observe the mapping.

Control over the path means deciding which steps are allowed and when. A graph exposes these choices through node connections. Plain Python expresses them through conditionals and function calls. A library loop can place some decisions inside model responses.

Control over recovery means deciding what happens after partial progress. A plain function can return an error immediately. A graph with a durable saver can resume. A helper might retry a validation failure while the surrounding application handles persistence.

Ask which kind matters to the particular feature. A nightly batch of independent cards might tolerate restarting failed items from their original passages. A review involving three people may need to preserve every completed decision.

One option can score well on input control and poorly on recovery effort. A single rating out of ten usually hides this difference. A useful comparison records the requirement and the reason behind each judgement.

### Where Google ADK fits

Google's Agent Development Kit, commonly called ADK, offers tools for composing agents and coordinating workflows. Its workflow concepts include sequential execution, parallel execution and loops. The available interfaces vary by release and programming language.

A sequential workflow could draft a question, review its answer and format a result. Parallel work could generate candidate questions for independent passages. A loop could revise a candidate until a check passes or a small budget runs out.

A team already using that ecosystem might value its integration with existing development and deployment tools. A team maintaining a small offline application might place greater weight on the number of services it must operate.

A different family of agent libraries emphasises handoffs. A **handoff** transfers responsibility for a request to another specialised agent. A course assistant might route a question to a vocabulary specialist or a worked-example specialist. A handoff still needs clear ownership of context and budget.

The OpenAI Agents SDK is another example of a toolkit built around agent execution, tools and handoffs. You can evaluate those ideas without adding a fourth implementation to this chapter. The companion comparison remains local and uses no hosted model key.

A framework catalogue becomes stale quickly. The lasting distinction is which decisions are explicit, which are delegated to a model and which are made by the runtime. Draw those boundaries before treating two products as equivalent.

**Checked: 15 December 2026.** See the [Pydantic AI testing guide](https://ai.pydantic.dev/testing/), [output modes](https://ai.pydantic.dev/output/) and [ADK workflow guide](https://google.github.io/adk-docs/agents/workflow-agents/). The runnable experiment uses the versions locked in the companion.

## Build it

### Use one response in all three versions

The fake returns a pair of strings. The hand-built version validates the dictionary directly. The graph version validates it inside a node. The lightweight version supplies it to a test model as the arguments of a structured result.

The fake deliberately ignores the wording of the passage. This isolates wiring from generation. A production model must actually read the text. Passing this check with a new passage would establish no understanding of that passage.

Read the three entry points as implementations of the same small contract. Each accepts text and returns a Card. Shared imports, model definitions and the print loop sit outside the comparison.

**Chapter 3 · compare.py**

~~~python
from typing import Any, TypedDict

from langgraph.graph import (
    END,
    START,
    StateGraph,
)
from pydantic import BaseModel, ConfigDict
from pydantic_ai import Agent
from pydantic_ai.models.test import TestModel


class Card(BaseModel):
    model_config = ConfigDict(extra="forbid")
    front: str
    back: str


def fake() -> dict[str, str]:
    return {
        "front": "Voice lifetime?",
        "back": "48 hours",
    }


def hand(text: str) -> Card:
    return Card.model_validate(fake())


class State(TypedDict, total=False):
    text: str
    card: Card


def node(s: State) -> State:
    return {"card": Card.model_validate(fake())}


def graph(text: str) -> Card:
    g = StateGraph(State)
    g.add_node("draft", node)
    g.add_edge(START, "draft")
    g.add_edge("draft", END)
    result: Any = g.compile().invoke(
        {"text": text}
    )
    return result["card"]


def light(text: str) -> Card:
    model = TestModel(custom_output_args=fake())
    agent = Agent(
        model, output_type=Card, retries=0
    )
    return agent.run_sync(text).output


if __name__ == "__main__":
    for run in (hand, graph, light):
        card = run(
            "Voice checkpoints last 48 hours."
        )
        print(run.__name__, card.back)
~~~

**Expected output**

~~~text
hand 48 hours
graph 48 hours
light 48 hours
~~~

### Count what you can reproduce

Count nonblank lines inside each implementation, including the function or class header. For the graph include its state declaration and node. Exclude imports, Card, the shared fake and the loop that prints results. These rules produce a count another reader can verify.

The hand function occupies two lines. The state declaration uses three, the node uses two and the graph function uses nine. The lightweight version takes six lines. Formatting a call across several lines can change these counts without changing behaviour.

The table reports observations for this exact task. The last column identifies a dependency you would have to replace. It also gives a clue about the likely cost of leaving.

| Path and lines | Control | Debug entry | Lock-in |
|---|---|---|---|
| Hand · 2 | Direct parse | Function | Card schema |
| Graph · 14 | Named route | Node update | State and edges |
| Light · 6 | Typed result | Run messages | Agent output API |

The graph constructs and compiles the workflow inside the function. That keeps the entire example together. A service would normally consider reusing a compiled graph and separating initialisation time from request handling.

The lightweight path also constructs an agent for each call. An experiment timing this program unchanged would include setup for both. If you reuse one implementation's setup, give the others the same opportunity. Report cold and warm results separately.

### Open the hand-built version

The first function calls the fake and passes its dictionary into Pydantic. There is one obvious place to inspect a malformed result. Changing a field name creates a validation error immediately. No other component can silently request a second answer.

The price appears when you add a real provider. Somebody must build the model request, choose a structured response mode, handle truncation and map provider errors. The two-line measurement includes none of that work.

If you already have a reliable model adapter from Part 3, much of this cost has been paid. Reuse changes the decision. A new project without an existing client might benefit more from a library that supplies these capabilities.

Suppose a reviewer asks where the question text entered the fake. It never did. You can confirm that by stepping through the hand function. This observation is a useful reminder that equal output can hide missing input propagation.

### Open the graph version

The state contains the input and a later card. The node receives the state and returns a partial update. The entry edge leads to that node and the exit edge finishes immediately. There is no checkpointer in this version.

The result arrives through a dictionary. The program extracts the typed object and returns it through the same interface as the hand function. An application outside the function never needs to know the internal field layout.

If a later requirement introduces review, this node can become the drafting step of Chapter 2. That possibility has some value. It becomes a poor reason for adoption when no review is planned and every other task is equally simple.

Debugging starts with the node input. If the text is missing there, investigate the graph entry and state declaration. If the card is correct at the node but missing afterward, inspect the update keys and final state. Each observation eliminates a class of explanations.

### Open the lightweight version

The test model receives explicit output arguments. The agent receives the expected result type. Running it synchronously returns a result wrapper whose output is a Card. This is a real library interaction with a deliberately controlled model.

For an asynchronous web service, avoid nesting a synchronous event-loop runner inside an active event loop. Use the library's asynchronous execution interface appropriate to the installed version. A command-line demonstration and a web handler have different calling environments.

When an output fails, inspect the recorded messages and the underlying validation error. Did the model attempt the expected result type? Did it supply a string where an object was required? Did the library request a repair?

A test double can verify the way the library processes an object. A separate integration test must verify that a chosen local model and endpoint actually support the selected output mechanism. Compatibility with a text chat endpoint alone leaves that question open.

### Trace a deliberately bad example on paper

Imagine replacing the answer field with a number. Under the schema used here, a raw integer fails the expected string contract. The plain function raises a validation error. The graph encounters that error inside its draft node.

The lightweight path may surface a library-level failure after its output validation policy runs. Requiring identical exception classes would make the comparison needlessly dependent on implementation details. Require the same application outcome and preserve diagnostic causes internally.

A useful normalisation layer can return invalid output, insufficient evidence, unavailable model or successful card. Each category gives the caller an action. Only certain failures should consume another attempt.

Now replace the answer with the string seven days. All three implementations can accept the structure. The application needs a separate evidence test to detect the wrong schedule. A type system cannot tell you which fictional retention rule applies.

This is why your test suite should contain both malformed objects and well-formed contradictions. The first tests the client boundary. The second tests the product.

### Compare with real traffic fairly

Suppose you have thirty permitted passages and a local model. Use the same model revision and a stable prompt wherever the interfaces allow. Record the actual prompt and schema token counts. A tool-based path might append additional descriptions.

Alternate the order of runs. If one version always goes first, it may pay the cost of loading the model. If another always goes last, it may benefit from a warm prefix cache. Repeat enough times to see whether the ordering matters.

Separate total elapsed time from time spent inside the model service. A framework that adds five milliseconds matters differently for a ten-millisecond operation and a four-second generation. Report the magnitude beside the percentage.

Count successful first attempts, repaired answers, final failures and unsupported claims. Record how many cards a reviewer accepts without edits. A reduction in parsing failures can coexist with a rise in factual errors.

For example, suppose path A returns 27 valid objects and 25 supported cards. Path B returns 30 valid objects and 23 supported cards. If you rank by shape alone, B wins. If the user needs usable revision cards, A deserves closer attention.

A small sample can reveal a failure mode without proving a general winner. Inspect the cases where the paths disagree. Repeating a comparison on new source groups provides stronger evidence than rerunning the same familiar paragraphs.

### Three decisions for one product

For a batch import, each row already has a source, a stable identity and a database status. A worker can read pending rows and mark each completed result. The existing queue handles recovery. A small typed call inside that worker may be enough.

For an interactive review, the reader can ask for edits, leave the application and resume later. Decisions depend on previous revisions. A graph can expose this structure, especially if the team already operates durable checkpoints.

For a strict transformation, such as deriving a citation link from a known record identifier, a model call adds uncertainty. Use a deterministic function. A framework can still call it as part of a larger process.

The same product can use all three choices. Keep their contracts small. A graph node may call a lightweight helper, which calls a model adapter. That composition is reasonable only if you know which layer owns retries, tracing and cancellation.

A common failure begins when every layer independently provides a default retry policy. You saw the multiplication in Chapter 1. A practical design picks one owner for each failure class and verifies the total number of attempts under a forced failure.

### Write a decision that can expire

A useful record begins with a dated observation. The study-card preview currently needs one typed result, no tools and no persistence before the result returns. Our existing adapter already supports the local client.

The decision can then be short. Keep the hand function for this path. Use the graph for resumable review. Reconsider the lightweight helper if new model integrations make schema translation expensive or error-prone.

Name the evidence that would change the decision. Three incompatible provider schemas, repeated validation bugs or a requirement for model-chosen tools could justify another trial. A new package release alone says little about your need.

Include an exit plan. The caller accepts a Card or a documented failure. Replacing the implementation requires reproducing those outcomes and the budget contract. Existing saved cards keep their ordinary application format.

When a teammate later asks why the project uses two styles, the record answers in terms of workloads. That is a stronger explanation than a general preference for a programming tool.

## What goes wrong

### The shortest version gets all the credit

The benchmark excludes client creation, persistence and retries that only one option provides. State exactly which responsibilities are shared. Repeat the comparison for the real feature before choosing a framework.

### A test model makes every prompt look good

The same result appears even for an unrelated paragraph. The fake supplied predetermined fields. Inspect input propagation with a recording double and measure language behaviour separately on live, permitted data.

### Every exception becomes a model failure

A missing graph update and a rejected schema both return the same generic message. Preserve a diagnostic cause and stage. Translate failures into a small set of useful outcomes at the outer boundary.

### A web handler fails while the script works

The script controls its own event loop. The web server already has one. Use an asynchronous call from the handler and carry cancellation through the request. Check for synchronous work that still blocks other requests.

### A provider switch changes the bill

A new output mode includes a schema and extra repair messages. Compare actual requests, input tokens and attempt counts. Keep the first-pass and final acceptance rates separate.

## Interview corner

**How would you compare three agent libraries fairly?**

I define one task, shared inputs, a failure contract and a measurement boundary. I report setup separately and inspect actual model requests before attributing differences to orchestration.

**What does a typed model result guarantee?**

It satisfies the checks expressed by the type and validators. Evidence, authorisation and usefulness require their own tests.

**When would you avoid a graph despite having one available?**

I would avoid adding a graph to a single transformation whose caller already handles persistence and recovery. I would reconsider when branching or long-lived decisions become central.

## Shelf step

Choose a single interface for the component that turns an authorised extract into a draft. Preserve the source revision outside the generated text. Pass the same draft format to the reviewer regardless of the underlying framework.

Keep the graph experiment from Chapter 2 focused on waiting and recovery. For the draft generator, record which responsibilities your current client already satisfies. Compare the missing work against the typed helper before introducing another dependency.

The next decision moves below the framework. A perfectly orchestrated request can still produce a poor question. You need to find out whether the problem lives in the instruction, the supplied evidence or the model's learned behaviour.

## Recap

- Define one workload before comparing abstractions.
- Count shared and implementation-specific work separately.
- Inspect the actual requests behind typed results.
- Preserve application-level outcomes when library exceptions differ.
- Choose orchestration and generation tools according to their separate responsibilities.

## Workbook pointer

Exercises: Workbook 9, Chapter 3.
