# 1. Agentic RAG and research agents

## What you will build

A reader asks how long a voice checkpoint survives. One note names the rule. A second note gives the duration. A third offers a convincing answer for a different kind of checkpoint. You will build a small research agent that follows the right reference, returns two citations and stops when evidence disappears. This is a useful skill whenever a product depends on several records that change independently.

## Java bridge

> Picture a Java service that resolves an order to a shipping plan and then reads the plan's delivery terms. The order number and plan identifier have different meanings. Following the correct foreign key matters more than finding similar descriptions. An agent can suggest which relation to follow. Your service still controls the lookup, the join and the fields that reach the reader.

## Concepts

### The answer that sounded familiar

At the end of Part 7, you could ask Shelf a question aloud. You could open the cited passage through another client. Now listen to a new exchange from our fictional study library.

“After I interrupt a spoken lesson, how long will my checkpoint stay available?”

“Seven days.”

The voice is clear. The citation opens. The quoted sentence says exactly seven days. Yet the reader returns two days later and the checkpoint has expired.

Look at the heading above that sentence. It says *Typed reading sessions*. The speech chapter contains no duration at all. It points to a small schedule called V2. That schedule specifies 48 hours for voice checkpoints. Every individual word in the first answer came from the library. The mistake was deciding which passage applied.

This distinction will carry through the book. **Evidence** is material that supports a particular claim under particular conditions. A passage can be accurate, current and irrelevant. You need to check the relationship between the question, the claim and its source.

Our library rules are invented teaching data. They describe no actual retention setting in Shelf, Ollama or your phone. Giving them precise values lets you detect a change without asking a second model to judge the prose.

### Give retrieval a decision

Retrieval means selecting material from a collection. Generation means producing a response. Retrieval-augmented generation, usually shortened to RAG, connects the two. In a simple pipeline, each question produces a search, several passages and an answer.

That sequence works well for many questions. Keep it as a baseline, a system whose behaviour you can compare with a proposed change. Adding choices gives an agent more opportunities to help and more opportunities to waste time.

Suppose your next four requests are a greeting, a rewrite, a question about one chapter and a comparison across editions. The greeting needs no library access. The rewrite can use the sentence already supplied. The chapter question needs one source. The comparison needs two compatible editions and a rule for describing differences.

An **agentic** retrieval system can choose its next operation after observing a result. It might ask for clarification, search a collection, open a reference, request another source or finish. A choice can come from a model, a deterministic rule or a combination. The important property is that observations can change the remaining work.

Here is the first decision table for our reader.

| Request | First move | Stop when |
|---|---|---|
| Greeting | Reply locally | Greeting returned |
| “How long?” | Clarify | Reader names the item |
| Voice lifetime | Find the voice rule | Linked schedule verified |
| Compare lifetimes | Resolve both schedules | Both scopes supported |

The table leaves out an important case. A reader may ask for a chapter they cannot access. The service must check permission before releasing its title, excerpts or existence. The planner only sees tools and results appropriate for the current reader.

### Decide what can change

A reliable way to decide whether to retrieve is to identify the source of truth. Ask what could make a proposed answer wrong tomorrow. A sentence supplied for shortening stays the same during the turn. A library rule might change tonight. A request for the latest rule needs an authoritative version.

Now change the wording. “Summarize what you told me about checkpoints yesterday.” That request concerns a previous answer. Opening today's schedule could silently rewrite history. The relevant material is the permitted conversation record. If you cannot recover it, say so. You can separately offer the current rule.

A follow-up such as “Is that still true?” changes the task again. Recover the earlier claim and verify it against today's active schedule. Store which version supported each statement. The reader can then understand why the two answers differ.

Treat an explicit citation request as a reason to locate evidence even when you know the likely answer. A correct recollection cannot tell you which page the reader can open. A confident model response gives you no guarantee that the edition still exists.

### Turn one question into smaller questions

A **sub-query** is a focused request for one piece of information. The original question contains the object, the operation and a condition. Here the object is a checkpoint. The operation is finding its retention period. The condition is that the lesson was spoken.

The first useful sub-query asks which schedule governs checkpoints for spoken lessons. It deliberately leaves out the likely duration. Including “seven days” would encourage the search engine to find passages containing a number you have yet to establish.

The first result gives you a new fact. The voice chapter points to V2. The second sub-query can now request schedule V2 by its exact identifier. That identifier came from an observation. You could not reliably have written the second query before the first result arrived.

Each dependent retrieval is a **hop**. A two-hop answer needs evidence for the connection as well as the destination. The voice note establishes applicability. The schedule establishes duration. Saving only the last passage loses the reason you chose that schedule.

A comparison introduces a different structure. You can find the text and voice notes independently. Once you have each reference, you can open its schedule. Parallel work can reduce waiting, though it still consumes two searches and two reads. You will measure that difference in Chapter 3.

### Know when to search and when to open

Search ranks candidates. Opening a known identifier retrieves a particular record. Confusing the two causes subtle errors. A similarity search for V2 might return a discussion of V2, a draft named V20 or a migration note explaining its replacement.

Prefer exact reads once you have a stable key. Carry the collection, edition and revision alongside it. Two libraries might each have a V2. Even within one collection, a label can survive an edit that changes the duration.

A **revision** identifies a particular version of a record. An **effective interval** says when a rule applies. They answer different questions. You might publish a revision today that becomes effective next month. A request about last Tuesday needs a rule covering last Tuesday.

Suppose V2 revision 3 says 48 hours and revision 4 says 24 hours starting Friday. On Thursday, the newest document describes a future rule. Selecting the highest revision gives the wrong current answer. Use the requested date and the collection's published rules for resolving overlapping intervals.

When two equally authoritative records disagree, preserve the disagreement. “The voice note points to V2, but two active copies disagree about the duration” is useful. A fabricated average such as 36 hours has no support in either source.

### Keep a record of claims

A **claim** is one statement that can be checked. “Voice checkpoints last 48 hours and can be renewed” contains two claims. The schedule in our library supports only the first. A single citation at the end may make both appear verified.

Represent each claim with its subject, relation, value, units and supporting references. For this example, the subject is a voice checkpoint. The relation is retention. The value is 48 and the unit is hours. The support contains the voice note and schedule V2.

Separate fields let you perform inexpensive checks. You can require a positive duration, a recognized unit and an applicable revision. You can compare a quote with the actual text. You can reject an identifier outside the retrieved set. Each check catches a different class of mistake.

Some statements require interpretation. A passage saying “remove after two calendar days” may differ from “remove after 48 hours.” The rule might count local midnights. Preserve the source wording when the conversion requires assumptions. The reader can see the precise rule without inheriting an undocumented interpretation.

### Bound the investigation

A research agent can keep finding related material forever. A **budget** sets a limit on the resources one request may consume. Choose bounds for tool calls, total time, input size and repeated references. Count unsuccessful attempts as work.

Imagine a path from the voice note to V2, then to an appendix that points back to the voice note. A set of visited record revisions lets you recognize the cycle. The first repeated reference is a reason to stop that branch. Other independent branches may still contain useful evidence.

A different loop occurs when every query is a paraphrase. The text changes while the same three passages return. Track newly supported claims after each round. If two searches add no evidence, a clarification may be more helpful than a third search.

Your stopping rule should also describe what the reader receives. A complete chain produces a supported answer. An unresolved ambiguity produces a precise question. A missing schedule produces a statement about missing evidence. A service outage deserves a temporary failure message. These outcomes will need separate scores.

### Work out whether the extra hop pays

Consider 100 invented questions. Forty are greetings or rewrites. Forty need one read. Twenty need two dependent reads. An unconditional one-read policy spends 100 reads and cannot complete the last twenty using that path alone.

A perfect routing decision spends 40 reads on the single-source group and 40 on the dependent group. That makes 80 reads. If each read takes 60 milliseconds, the collection handles 4,800 milliseconds of total read work. The original policy used 6,000.

Now give the planner a cost of 30 milliseconds on every request. Its total planning work reaches 3,000 milliseconds. Counting both stages gives 7,800 milliseconds. The adaptive design completes harder questions, yet consumes more total processing time.

A simple greeting rule might remove some planning calls. A direct key lookup might reduce a hop's cost. You need a real distribution of questions before choosing either change. Report how many answers became supported alongside the time spent. A saved search has little value when the reader receives an unsupported answer.

## Build it

*Checked: 15 December 2026 · Pydantic v2 and the optional Ollama interface. See the source notes.*

### Start with a library small enough to inspect

Open the companion folder named `book-8/code/ch01`. The program uses three cards. A card is a record containing a key, a line of text and an optional reference. We make these records immutable so the example cannot accidentally rewrite an existing schedule while answering.

The example uses Pydantic to validate the card structure. A type tells you which values can occupy a field. It cannot tell you whether the contents are true. The fixture, meaning the prepared data for a repeatable test, supplies the trusted relation between voice and V2.

The fake model recognizes two exact inputs. This keeps the planning decision visible. An unfamiliar phrasing goes to clarification. That limitation is deliberate. A language model can later suggest the same small set of choices while your program keeps control of the reads.

Run `uv run python code/ch01/research.py` from the book directory. The following file is complete.

```python
from pydantic import BaseModel, ConfigDict


class Card(BaseModel):
    model_config = ConfigDict(frozen=True)
    key: str
    line: str
    follows: str | None = None


def fake_model(question: str) -> str:
    if question == "Hello":
        return "greet"
    if question == "How long is a voice checkpoint kept?":
        return "voice"
    return "clarify"


def research(q: str, index: dict[str, Card]) -> str:
    plan = fake_model(q)
    if plan == "greet":
        return "Hello!"
    if plan != "voice":
        return "Which record do you mean?"
    first = index.get(plan)
    if not first or first.key != plan or not first.follows:
        return "Missing link"
    rule = index.get(first.follows)
    if not rule or rule.key != first.follows:
        return "No verified rule"
    if rule.key != "V2" or not rule.line.strip():
        return "No verified rule"
    return f"{rule.line} [{first.key}, {rule.key}]"


def cards() -> dict[str, Card]:
    return {
        "voice": Card(key="voice", line="See V2.", follows="V2"),
        "V2": Card(key="V2", line="Keep for 48 hours."),
        "T2": Card(key="T2", line="Keep for 7 days."),
    }


if __name__ == "__main__":
    data = cards()
    question = "How long is a voice checkpoint kept?"
    print(research("Hello", data))
    print(research(question, data))
    del data["V2"]
    print(research(question, data))
```

**Expected output**

```text
Hello!
Keep for 48 hours. [voice, V2]
No verified rule
```

### Read the three runs as evidence

The greeting returns before the first dictionary lookup. A dictionary maps keys to values. A greeting would still work with an empty dictionary. That gives you a direct way to test the decision to skip retrieval.

The second call gets the voice card. Its reference supplies the key for the next lookup. The guard checks that the returned object's identity agrees with that key. It also requires the expected schedule for this tiny library. The program copies the verified line and appends both identifiers.

The last call removes the schedule while leaving the voice card in place. The text schedule remains available and looks extremely tempting. The missing lookup still ends the investigation. The agent has evidence for the relationship and none for the duration.

Notice the difference between deleting a dictionary entry and changing a card. A frozen record prevents assignments to its fields. The collection can still change between requests. In a shared system, it could even change between two reads within the same request.

### Decide what to freeze

Imagine an editor changes the voice note while your agent opens V2. The note now points to V3. Your two reads may describe different moments. A **snapshot** is a consistent view of the relevant data at one point in time.

One option is to resolve a collection revision at the start. Read both cards within that revision. Another is to check the note's revision again before releasing the answer. If it changed, discard the unsupported chain and try again within your remaining budget.

Access decisions need their own freshness rule. A stable snapshot of content should never preserve access after a reader loses permission. Recheck authorization before delivering protected material. This includes saved citations, cached answers and any speech waiting to play.

The hard-coded V2 guard is appropriate for a fixed teaching fixture. A real collection needs a maintained mapping or a validated reference field. Otherwise the next legitimate schedule change would require editing the program. Keep the test for V2 as a historical example tied to its original collection revision.

### Replace the planner carefully

**Runs on your machine.** The optional local example in the companion sends a public synthetic question to Ollama. It accepts a small set of route names. An unfamiliar reply produces a clarification. Your service can validate the route before deciding which collection to read.

A model choosing the right route can still extract the wrong subject. “Compare voice with text” requires both subjects. A planner that returns only voice has produced a valid route and an incomplete plan. Represent the requested subjects explicitly when the task becomes more complex.

Before rendering an answer, compare the set of requested claims with the supported set. For a two-part comparison, one verified duration supports a partial answer. State which duration remains unresolved. A reader should never have to infer whether silence means equality, absence or failure.

### Choose an answer a reader can verify

A spoken answer can be brief. “The voice schedule says 48 hours. I’ve opened both references.” The screen can show the note that names the schedule and the line that sets the duration. A reader investigating an apparent discrepancy can inspect either one.

Preserve the evidence identifiers separately from the generated words. The interface can then open a known record through your existing reading service. A model-generated link could point somewhere else. Construct navigation from an authorized identifier and the selected revision.

The final check compares the wording with what you established. “Exactly 48 hours after interruption” adds a starting event. Our cards specify a duration and leave the start unspecified. Even a clean two-hop answer can overstate its evidence by adding four innocent words.

### Follow a correction across two turns

A reader first asks about a voice checkpoint and then says, “Actually, I meant the typed one.” A useful history stores the subject separately from the question's purpose. Keep the request for a duration. Replace the subject with text. Discard support that depended on voice.

This sounds easy until you look at an ordinary conversation transcript. The previous answer contains the number 48 and two source names. A model seeing that text may repeat them. Mark the earlier evidence as belonging to the earlier subject. Send the new retrieval step only the facts it needs.

Now suppose the reader adds, “Which gives me longer?” You need both durations again. You can reuse the earlier evidence if the edition and permissions remain valid. Convert seven days to 168 hours only if days mean fixed periods of 24 hours. Under that assumption, typed checkpoints last 120 hours longer.

The comparison introduces a derived claim. Neither source says “120 hours longer.” The system calculates it from two values. Save the input references and the arithmetic operation alongside the result. The interface can display the calculation when a reader opens the comparison.

This small conversation exposes a weakness in evaluating one question at a time. A model might answer both standalone questions correctly and fail when the subject changes. The stored history becomes part of the input. Your test collection needs complete conversations with expected transitions.

The single-question listing deliberately sends both follow-ups to clarification. Acknowledging that boundary helps you describe the next feature precisely. You can measure whether carrying a resolved subject improves follow-up answers without changing how the system handles a fresh ambiguous request.

There is also a privacy benefit. A structured record containing the subject and allowed revision may replace an entire transcript for this particular task. Keep only the state that serves a defined purpose, subject to your retention choices.

## What goes wrong

### The first result contains a convincing number

You see seven days in the answer even though the voice note appears among the results. Inspect which passage supplied the number. Require a relationship from the requested subject to the selected schedule. Increasing the number of retrieved passages can simply provide more wrong numbers.

### The agent asks the same question in different words

The tool log contains several searches with nearly identical result identifiers. Count distinct evidence added per attempt. Stop a branch with no progress, then either clarify the missing condition or explain which reference could not be resolved.

### A correct answer has an unusable citation

The reader opens the current edition and cannot find the quoted line. Compare the revision used at answer time with the revision shown by the viewer. Preserve revision-aware links where access permits. Explain when a cited edition has become unavailable.

### The checker agrees with everything

The answering model receives its own draft and declares it correct. Give the checker the original question and exact source passages. Verify identifiers and units in code first. Test the checker against a deliberately mismatched text schedule to measure whether it notices the difference.

## Interview corner

**When would you skip retrieval?**

I would skip it when the task can be completed from supplied material and needs no external verification. A greeting is straightforward. A request for a current policy needs a fresh source.

**What makes a retrieval task multi-hop?**

A later lookup depends on information discovered during an earlier lookup. The voice note supplies the schedule key. I preserve both records so the reader can verify why the schedule applies.

**How do you prevent an agent from researching forever?**

I bound attempts, elapsed time and context size. I track visited revisions and newly supported claims. When progress stops, I return the best supported result with its limits.

## Shelf step

Give your existing reading service a result that distinguishes an answer, a clarification, missing evidence and temporary unavailability. Carry the authenticated reader and collection revision through every read. Allow the planner to request a search or an exact open within that scope.

Reuse the same result for your spoken interface and your Model Context Protocol client, usually called an MCP client. A reader who hears a duration should be able to inspect the two supporting cards through the other interface.

Keep a compact record of the operations performed. For this case you need the decision, the two record identities, the outcome and the number of calls. The next chapter uses these observations to catch a release that sounds correct while doing unnecessary work.

## Recap

- Choose retrieval according to the source of truth for the request.
- Use a discovered reference to guide a dependent read.
- Preserve evidence for applicability as well as the final value.
- Limit research by cost, time and progress toward supported claims.
- Match the strength of your answer to the evidence you actually found.

## Workbook pointer

Exercises: Workbook 8, Chapter 1.
