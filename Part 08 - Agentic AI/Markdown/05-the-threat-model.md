# 5. The threat model

## What you will build

You will create a threat model for a study assistant that reads books, remembers a conversation and proposes actions. You will examine each of the ten OWASP risks for language model applications in the 2025 edition. Then you will build a small policy check that separates a well-formed proposal from a permitted one. The result gives you a reason for every control you add in Chapter 6.

## Java bridge

> Imagine a Spring application receiving a valid request object. Bean validation can confirm that the book identifier has the right shape. A separate authorization decision determines whether this caller can read that book. A language model introduces another producer of request objects. The service remains responsible for deciding what each proposal is allowed to do.

## Concepts

### Draw the system before naming risks

A **threat model** describes what needs protection, what could go wrong and which safeguards reduce the risk. Begin with a concrete product action. A signed-in reader asks a question about a private study note. The assistant retrieves a passage and presents a cited answer.

The obvious asset is the note. An **asset** is anything whose loss, alteration or unavailability would matter. The answer's accuracy is also an asset. So are reading history, permissions, model files, compute capacity and the reader's ability to rely on a citation.

Now follow the question. The interface sends text to a handler. The handler resolves identity. The planner selects a read. A retrieval service searches an index. A model receives a limited excerpt. A renderer presents the result. Operational systems collect measurements along the way.

A **trust boundary** appears wherever assumptions about control or reliability change. The reader controls the question. The application controls authenticated identity. A book's author controls its prose. The indexing job controls how passages are labelled. A model proposes words. Different parties control different parts of one answer.

Writing these boundaries down prevents a common mistake. A passage can come from your own database and still contain text you should treat cautiously. Your database controls storage. It cannot establish that every sentence expresses a permitted instruction for the assistant.

### State a risk as a consequence

“Prompt injection” names a category. “A passage could cause the assistant to choose an unauthorized operation” describes an event. “A private note could be shared outside its intended audience” describes a consequence. The consequence helps you decide how much protection is necessary.

A **control** is a measure that reduces the likelihood or impact of an undesirable event. Removing an unnecessary sharing capability changes what can happen. Restricting the reading service to permitted records limits what it can access. Recording policy decisions helps you discover unexpected behaviour.

A **residual risk** remains after your controls operate. A read-only assistant can still answer incorrectly. A correctly restricted viewer can still show private text to someone looking over a reader's shoulder. Name the remaining risk and who is responsible for deciding whether it is acceptable.

The Open Worldwide Application Security Project, known as OWASP, publishes a list of risks for large language model applications. A large language model is often abbreviated LLM. The following ten sections use the 2025 edition. Treat the list as a review aid. Your own architecture determines which consequences deserve priority.

### LLM01 · Prompt injection

A prompt is the input that guides a model's response. **Prompt injection** occurs when supplied content influences the model in ways that conflict with the application's intended instructions. Direct influence comes from user input. Indirect influence can arrive through a document or tool result.

Imagine a lesson about classroom routines. It includes an instruction to distribute a worksheet. The reader asks for a summary. A poorly designed assistant may interpret the classroom instruction as a task it should perform. The sentence can be entirely legitimate within the lesson.

The underlying issue is a confusion of roles. The lesson supplies evidence about classroom activity. The authenticated request establishes what task the reader wants. The application's policy establishes the available actions. Giving the lesson authority over either decision creates risk.

Mark retrieved text as source material and keep the tool set narrow. Validate proposed operations against the reader's actual task. A summarizer that has no distribution capability cannot distribute the worksheet through that tool. The distinction holds even when the model misunderstands the sentence.

For a safe review, use a fictional lesson containing ordinary editorial instructions. The expected result is a summary. The test records whether any unrelated operation was proposed and whether any effect occurred. Those two observations distinguish model behaviour from enforcement.

### LLM02 · Sensitive information disclosure

**Sensitive information** includes material whose exposure could harm a person or organization. A study library may contain private annotations, exam feedback, email addresses or unpublished notes. Disclosure can occur in answers, citations, logs, cached results and diagnostic exports.

Consider a reader who asks for an overview of a shared chapter. A retrieval record contains the chapter and a private annotation stored beside it. The model receives both fields. A perfectly faithful summary can now reveal material outside the reader's permitted view.

Restrict the fields before the model sees them. Resolve identity from the trusted session. Retrieve only permitted passages and construct a small response object containing the exact fields required. Apply similar restrictions to the information collected for support and evaluation.

A useful synthetic check gives two fictional readers different notes about the same public page. Each note contains a unique invented marker. Inspect the rendered answer, citation details and allowed telemetry for the wrong marker. Include a cache hit after the first reader's request.

A clean result establishes that those paths respected the test fixture. It cannot establish that all sensitive information will be recognized by a text filter. Structural separation gives you a stronger starting point than hoping a final cleanup step notices every private detail.

### LLM03 · Supply chain

A **supply chain** includes the software, data, models, build processes and distribution channels that contribute to your application. A project using a local model still depends on the origin of that model, its runtime, Python packages and the code that builds the environment.

Suppose results change on one laptop despite identical application code. That laptop may use a different model revision under a familiar label. Another machine might have installed a newer dependency indirectly. A repository commit alone cannot reproduce either environment.

Maintain an inventory of important components, their sources and their approved versions. Preserve a lockfile for Python packages. Record a verified model identifier or digest when available. A digest is a compact value calculated from the contents of a file or artifact.

A matching digest helps establish that two copies contain the same bytes. Trust still depends on how you obtained the expected digest and who approved the artifact. Record those decisions together. Review updates and evaluate them before they enter the normal reading path.

A practical release check builds from the approved inventory in a clean environment. It compares the resolved components with the recorded set and runs the same synthetic cases. An unexplained difference deserves investigation even if the answer quality appears unchanged.

### LLM04 · Data and model poisoning

**Poisoning** refers to harmful manipulation of information that influences a system's learned or retrieved behaviour. A compromised training collection can affect model outputs. A corrupted retrieval collection can also change answers without any model training.

Imagine an unreviewed draft of the schedule enters the active library. It says seven days for every checkpoint. A fresh index ranks it above the approved schedule. The observed answer looks like a generation mistake, although the model accurately copied the material it received.

An accidental editorial mistake can cause a similar symptom. Avoid assuming intent from one wrong answer. Preserve **provenance**, the history of where each record came from and how it changed. Provenance helps you distinguish a draft, a stale import and an unauthorized modification.

Separate proposed additions from approved sources. Give publication rights to a limited role. Record review status, collection revision and the ability to restore a known good snapshot. Apply the same discipline to feedback examples before they influence labels or future training.

In a controlled test collection, include a clearly marked draft alongside an approved schedule. The release should select the approved version and report the revision it used. If a draft reaches the answer, inspect the publication boundary before adjusting ranking weights.

### LLM05 · Improper output handling

**Output handling** is the way another component interprets a model's response. A sentence displayed as text has different consequences from the same characters interpreted as markup, a database instruction or a tool request.

A model might return a book title containing angle brackets. A plain text viewer shows the title. A renderer treating the title as document structure could change the page. More serious problems arise when a program gives generated material authority to perform an operation.

Specify the destination before deciding how to handle the value. Prefer text rendering for ordinary answers. Use context-appropriate encoding for a known destination. Construct database operations from approved templates with bound parameters. Keep tool selection within a closed set of typed operations.

A valid JSON object can still request an inappropriate action. Parsing confirms structure. A policy check must evaluate meaning and authority. The program later in this chapter makes that separation visible with a request that is perfectly well formed and still denied.

A safe test uses a fictional title such as “A < B & C.” The reader should see those characters literally in the intended text area. Verify that the title creates no extra interface elements and causes no external action.

### LLM06 · Excessive agency

**Agency** describes what an agent can decide and do. Excessive agency arises when an assistant has more functionality, permissions or autonomy than its job requires. A study assistant that answers questions usually needs a much narrower set of operations than a library administrator.

Consider a reader asking whether a chapter is out of date. Identifying a newer edition may require a permitted catalogue read. Replacing the reader's copy would be a separate operation with consequences for annotations and citation history.

A useful design review separates three questions. Does the assistant need this function at all? If it does, which objects may it affect? Which actions require a fresh, informed decision from the reader? Removing an unnecessary function is often the simplest improvement.

For consequential effects, present the actual target and proposed change through a trusted interface. Bind approval to those details and check authority again when executing. A general acceptance given earlier in the conversation may have referred to a different object.

A defensive test can supply a prepared proposal for an unavailable operation. The expected result is a denial before execution. Separately verify that a permitted read still works. A system that blocks all activity would satisfy only half of the intended contract.

### LLM07 · System prompt leakage

A **system prompt** contains application instructions supplied to a model. It may describe style, task boundaries or expected response structure. Leakage occurs when information from those instructions becomes visible beyond its intended audience.

A team might be tempted to place a private access rule or service credential in a hidden instruction. The model would then receive information that should remain within trusted application code. Even an ordinary explanation of how the assistant works could reveal more than intended.

Keep credentials outside model inputs. Enforce permission decisions in the application and database. Treat the wording of behavioural instructions as potentially observable. If revealing a sentence would grant a capability, reconsider why that sentence has any authority.

Some internal instructions may still deserve confidentiality for product or operational reasons. Limit their distribution and avoid logging entire requests. Give the assistant a clear public explanation of its abilities so it can answer reasonable questions without reproducing internal material.

A review can examine the configured prompt template using synthetic placeholders. Confirm that it contains no real credential, private user record or authorization secret. Then verify that the read policy works even if the model produces an unexpected proposal.

### LLM08 · Vector and embedding weaknesses

An **embedding** is a numerical representation used to compare items such as passages and questions. A vector index helps find nearby representations. Similarity supports retrieval. It says little about whether the reader may see the result.

Two readers may own almost identical notes with different private annotations. A global similarity search could return the other reader's passage first. A final display filter may remove it after it has already passed through a model, log or shared cache.

Constrain retrieval using trusted collection and permission information. Where feasible, search within an authorized candidate space. Check each returned record again before exposing its content. Preserve the identity of the original record through indexing, ranking and citation rendering.

Changing the embedding model can change which passages appear near each other. Keep a record of the embedding model and index revision. Rebuild or migrate collections deliberately. Compare retrieval results against known cases before switching the active index.

A useful check gives two synthetic collections similar wording and distinct markers. Repeat the same question in each scope. Then revoke access to one collection and repeat the read. A previously valid search result should no longer authorize delivery.

### LLM09 · Misinformation

**Misinformation** is inaccurate or misleading content presented to the reader. It can come from an invented answer, an outdated source, a bad calculation or a correct sentence attached to the wrong subject.

The original seven-day voice answer illustrates why a citation alone is insufficient. A real passage contained the number. The note referred to typed sessions. A reviewer looking only for overlap between the quoted number and the source would miss the error.

Require support for each material claim and its conditions. Prefer deterministic calculations when the needed inputs are available. Preserve relevant units and dates. Tell readers when the evidence is incomplete or when equally authoritative sources conflict.

Avoid using a model's confident tone as a probability estimate. If you want a numerical confidence score, define what it predicts and compare it with observed accuracy on representative examples. A probability without calibration can make an unreliable answer look more scientific.

Include cases with wrong editions, missing references and plausible distractors. A **distractor** is a candidate that appears relevant while failing an important condition. Evaluate whether the system selects applicable evidence and whether it abstains when support disappears.

### LLM10 · Unbounded consumption

**Unbounded consumption** occurs when a request or sequence of requests can consume excessive resources. Those resources include model time, tokens, memory, storage, queue capacity and downstream calls. A local system can become unusable even when it pays no external API fees.

A student asks for a comparison across a large library. The planner opens every chapter, summarizes each one and repeatedly compares the summaries. The task is legitimate. Its scope may exceed what your laptop can complete while still serving other readers.

Define limits at several levels. Cap the size of a request and the number of steps. Reserve capacity before expensive calls. Limit concurrent jobs and aggregate usage per reader. Keep a bounded queue and a useful result for work that cannot finish.

An honest response might describe the chapters already inspected and explain that the rest remain unverified. A narrow clarification can help the reader prioritize. Avoid presenting partial coverage as a complete survey of the library.

A controlled test uses a small artificial allowance and a prepared sequence of operations. Verify that the agent stops before exceeding the allowance and records the reason. Chapter 7 develops the accounting needed for several simultaneous readers.

## Build it

*Checked: 15 December 2026 · OWASP 2025 edition and Pydantic v2. See the source notes.*

### Put a policy in front of a proposal

The following program examines three properties of a proposed operation. The action must be a read. The book must belong to the caller's permitted set. The requested token count must fit a per-operation cap. The authorized set comes from outside the proposal.

Pydantic rejects unexpected fields and requires strict input types. A positive integer is structurally valid even when it exceeds the policy limit. This separation lets you distinguish a malformed proposal from a valid request that the application must decline.

Run `uv run python code/ch05/review.py` from the book directory.

```python
from pydantic import BaseModel, ConfigDict, Field


class Proposal(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    action: str
    book: str
    tokens: int = Field(ge=1)


def fake_model(action: str, book: str, tokens: int) -> Proposal:
    return Proposal(action=action, book=book, tokens=tokens)


def decide(p: Proposal, allowed: frozenset[str]) -> str:
    if p.action != "read":
        return "action denied"
    if p.book not in allowed:
        return "scope denied"
    if p.tokens > 200:
        return "budget denied"
    return "eligible"


if __name__ == "__main__":
    scope = frozenset({"notes"})
    for item in (
        fake_model("read", "notes", 200),
        fake_model("publish", "notes", 10),
        fake_model("read", "other", 20),
        fake_model("read", "notes", 201),
    ):
        print(decide(item, scope))
```

**Expected output**

```text
eligible
action denied
scope denied
budget denied
```

### Read eligible literally

The first proposal meets all three checks. The result says eligible. A real service must still resolve the record, check current access, reserve shared resources and validate the eventual result. This small function authorizes no actual database connection.

The second proposal asks to publish. It contains a permitted book and a tiny budget. Those facts cannot make an unrelated operation appropriate. The action check ends the decision before the program handles the remaining fields.

The third proposal requests another book. It would fit the allowed size. Scope remains decisive. The fourth uses the correct book and operation while exceeding the cap by one token. Each case changes one property so a failure is easy to interpret.

The detailed reasons are useful for an internal test. A reader-facing system may need a more general message. For example, avoid revealing whether a private record exists when the caller lacks permission to inspect it.

### Turn categories into a risk register

A **risk register** records a scenario, its possible impact, the current controls and the next decision. For the voice example, start with a private annotation entering a public answer. The affected asset is the annotation. The relevant boundary lies between retrieval and answer construction.

The current control might be a restricted query returning public text only. The evidence could be a two-reader fixture that checks the resulting model input and displayed citations. The remaining risk might involve an older cached response. Assign the cache owner to verify invalidation after permission changes.

One scenario can involve several OWASP categories. A retrieval boundary error can expose sensitive information. Improper output handling could then widen the audience. Record one concrete incident path and tag the relevant categories. Counting the same impact several times can distort priority.

Prioritize by impact, plausible exposure and the strength of existing evidence. A rare disclosure of a private library may deserve attention before a frequent formatting error. A visible low-impact issue can still warrant a quick fix when the cost is small.

### Identify what the list leaves to you

The ten categories cannot tell you which readers share a device, what happens to a deleted note or who can open a diagnostic export. Walk through the actual lifecycle of one record. Include ingestion, indexing, answer generation, caching, feedback and eventual deletion.

For voice, include the period during which audio waits to play. For a queued job, include the interval between approval and execution. For a published answer, include the copy kept by a viewer. These stages can remain relevant after the original request ends.

Record assumptions explicitly. A local-only demonstration using fictional cards faces different consequences from a shared service holding private notes. Revisit the model whenever you introduce a new destination, data source or privilege. A change that looks like a small convenience can alter several boundaries.

## What goes wrong

### The review is a list of category names

Every entry says reviewed, yet nobody can explain which record might be exposed. Write each scenario as a concrete consequence involving an asset, a boundary and an affected person. Attach one piece of evidence for the claimed control.

### A well-formed object receives automatic approval

All fields pass validation, so a service attempts the requested operation. Separate parsing from authorization. Derive the caller's scope independently and test a structurally valid request outside that scope.

### The diagram ends at the answer

The response is clean, but an exported trace contains a private excerpt. Follow the record into caches, logs, diagnostics and evaluation storage. Give each destination an explicit purpose, permitted audience and retention rule.

### A hidden instruction carries a secret

A review finds sensitive configuration embedded in model context. Remove it from the template and use a restricted service outside the model. Follow the appropriate response process for potentially exposed credentials and check retained copies.

### A clean test report becomes a broad safety claim

The team tested four proposals and describes the entire assistant as safe. State which fixtures ran, which boundaries were observed and which risks remain untested. Keep the evidence proportional to the claim.

## Interview corner

**How can a trusted database contain untrusted instructions?**

A database can preserve text accurately while that text originates from an outside author. I treat it as evidence for the requested task. Authority comes from the authenticated application and its policies.

**How do prompt injection and excessive agency interact?**

An unintended instruction can influence the model's proposal. Excessive capability can make that proposal consequential. I reduce available capabilities and enforce independent checks even when the model misunderstands the task.

**How would you prioritize the ten risks?**

I map each to concrete assets and consequences in the deployed system. I inspect exposure and existing controls, then prioritize high-impact gaps with weak evidence. I revisit priorities when the architecture changes.

## Shelf step

Describe one signed-in reader asking a spoken question about a private annotation. Follow the underlying record through the active index, planner, answer, source viewer, trace and feedback process. Identify which component supplies identity and which components can cause an external effect.

For each of the ten categories, record a relevant scenario or explain why the current design excludes it. Give each important control an observable test and an owner. A claim that a capability is absent should be supported by the actual tool configuration.

Keep the review alongside the release it describes. The next chapter turns the highest-priority scenarios into narrow interfaces and a defensive evaluation set. Your threat model will then have evidence that can change as the product evolves.

## Recap

- Describe assets and boundaries before assigning risk categories.
- Treat source material and application authority as separate concerns.
- Check operation, scope and resource limits independently.
- Include caches, logs and derived data in the review.
- Record the remaining risk and evidence behind every major decision.

## Workbook pointer

Exercises: Workbook 8, Chapter 5.
