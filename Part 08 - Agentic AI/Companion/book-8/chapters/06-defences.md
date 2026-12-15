# 6. Defences

## What you will build

You will design a reader that can quote a permitted passage without acquiring the power to publish it. You will build a typed boundary for model proposals, render a short quotation safely in an HTML text context and define a small defensive test set. The same design will guide database permissions, secret handling, telemetry and the review of new tools.

## Java bridge

> A Java interface can expose a single method for reading a public excerpt. The implementation may depend on a more powerful repository. If callers can also obtain that repository directly, the narrow interface offers limited protection. Place the restriction at the service boundary and back it with a database role that has only the permissions the service needs.

## Concepts

### Begin with a sentence about authority

“The reading assistant may quote a short passage from a book the current reader can open.” This sentence identifies a permitted action, a size limit, an object and a principal. A **principal** is the identity on whose behalf a system performs an operation.

Now consider what the sentence leaves out. The assistant has no reason to edit the book, change who can read it or choose a destination for publication. It does not need the reader's password. It needs a trusted decision about which records are visible.

**Least privilege** means giving a component only the permissions required to perform its intended work. Apply it to tools, database roles, files, network access and credentials. A beautifully restricted tool interface can still conceal a service running with unnecessarily broad access.

A useful design starts by removing operations. If a feature needs quotations, a quote operation may be enough. A general operation that accepts arbitrary database requests would require much more complicated validation. Every additional capability introduces another question for authorization and testing.

### Separate three decisions

The planner proposes an operation. A policy component decides whether the current principal may perform it. An executor performs the permitted operation with limited authority. These responsibilities can live in a small application while remaining distinct.

Suppose the planner proposes a quote of V2. A trusted session identifies the reader. The policy resolves the reader's current collection and permitted revisions. The executor receives a limited request for one approved passage. The model never chooses who the authenticated reader is.

A policy decision needs enough information to describe the actual effect. For a quote, include the object, revision and intended audience. For an edit, include the fields to change and the expected current revision. A vague approval for “work on my notes” is hard to enforce precisely.

Keep the final check close to execution. A decision made at planning time can become stale while a job waits. If access is revoked or the target changes, the executor must observe the new state. A queued action can require a new review.

### Give each tool a small contract

A **tool contract** describes its accepted inputs, possible results, effects and limits. A useful contract for opening an excerpt accepts an opaque passage identifier and a bounded length. It always acts within a collection supplied by the application.

An opaque identifier carries no authority by itself. Knowing the name of a passage cannot grant access to it. The executor looks it up within the permitted scope and checks the returned record. A missing result can be presented without exposing whether another reader owns the identifier.

A search tool needs a bounded result count and a clear collection scope. A citation viewer needs permission to open a specific revision. A feedback recorder needs the ability to append a limited event. None of these jobs requires changing the collection's access policy.

Limit outputs as carefully as inputs. If an excerpt service returns an entire chapter, a private annotation and internal metadata, every downstream consumer must remember which fields to discard. Construct a narrow response at the source. The safest unnecessary field is the one that never leaves its owner.

### Back the contract with a database role

A database **role** is an identity or group to which privileges can be granted. Separate the account that changes the database structure from the account that serves reader requests. A routine reading process should have little reason to own the underlying tables.

A **view** is a named query that presents selected columns or records. A reading view might expose a passage key, an approved revision and public text. A feedback writer may need permission to insert a small record without permission to read the entire review queue.

Column limits alone cannot separate two readers who use the same columns. **Row-level security** lets a database apply policies to individual records. PostgreSQL can restrict which rows a role may see or change. The exact behaviour depends on table ownership, role attributes and policy configuration.

A table owner normally enjoys privileges that an ordinary runtime role lacks. Some privileged roles can bypass row policies. Test with the actual restricted role. A successful demonstration using the migration account tells you little about the deployed reader's restrictions.

Connection pools introduce another concern. A connection can serve one reader and later another. If your policy depends on per-request identity, ensure that identity comes from the trusted application and cannot leak across transactions. Clear or scope it correctly even when an operation fails.

A database restriction also needs tests for derived stores. A vector index, an answer cache and an exported review file may each contain copies of protected material. Your PostgreSQL policy cannot automatically govern a copy already sent elsewhere. Enforce the same intended access at each boundary.

### Break the lethal trifecta

Simon Willison uses the phrase **lethal trifecta** for a combination of access to private information, exposure to untrusted material and an external communication capability. For this assistant, make a clear design rule. Never give a single agent all three.

A research reader may need private notes and outside documents. Remove its ability to send material to external destinations. A public catalogue assistant might fetch public information and share approved public references. Keep private notes outside its reach.

An external communication path can be easy to overlook. A rendering component may load remote images. A diagnostic integration may forward arbitrary text. A tool may accept a remote destination as an ordinary argument. Consider the complete environment available to the workflow.

| Component | Can read | Permitted effect |
|---|---|---|
| Private reader | Authorized notes | Local answer |
| Public importer | Reviewed public sources | Stage a draft |
| Review screen | Selected draft | Reader decision |
| Publisher | Approved final object | Fixed destination |

This table describes an intended design. The labels alone provide no isolation. Separate credentials, restricted connections and enforceable interfaces give the labels practical meaning. A private reader that can freely instruct a publisher still has an indirect communication path.

### Inspect the path between components

Imagine the reader produces an arbitrary paragraph and the publisher automatically forwards it. The two processes run on separate machines. The private reader cannot contact the final destination directly. Together they still provide a route for unreviewed private text.

A safer handoff can restrict publication to a pre-approved public record identifier. The publisher resolves that identifier against its own public catalogue. It never receives the private reader's free-form paragraph. This design works when the feature only needs to share existing public references.

When a user genuinely wants to publish new text, present the exact content and destination in a trusted review screen. The person can edit or reject the draft. Bind any approval to the reviewed version. Changes to the target or content invalidate the decision.

A **digest** of the reviewed object can help verify that the later object is identical. It cannot tell you whether the reader understood the action. Use plain language in the confirmation screen. Show the audience, material and consequences before the user makes a choice.

For the study assistant in this volume, the simplest design keeps publication outside the reading agent entirely. The user can inspect a quotation and decide independently what to do with it. This reduces the number of permissions and approvals your system needs to maintain.

### Treat tool output as evidence with a source

A tool can have a trusted transport and return untrusted content. The catalogue service may correctly retrieve a chapter authored by someone else. A note may contain examples of commands, editorial directions or dialogue. Their grammatical form gives them no authority over the application.

Preserve the origin of each field. The tool wrapper supplies the record identity and revision. The record author supplies the passage. The application supplies the current task. Keep these roles visible when constructing model inputs and when checking the result.

Clear delimiters and descriptions can help a model distinguish material from instructions. They are useful for comprehension. Your authorization decision must continue to work even if the model ignores every delimiter. The policy should accept only a limited proposal tied to the active task.

Tool results can also be malformed, enormous or missing fields. Validate their structure, bound their size and reject unexpected types. Avoid automatically copying an entire error object into a new model request. A short controlled error category usually gives the planner enough information to decide whether to stop.

### Render for a specific destination

**Output encoding** converts characters so the destination treats them as data. In an ordinary HTML text area, a less-than character can be represented as a character reference. A browser then displays the character as part of the text.

**Sanitisation** usually means removing or transforming material that a particular destination cannot accept safely. If a product must support rich markup, define a narrow set of permitted elements and attributes. Use a maintained sanitizer designed for that format. Plain text is simpler when formatting has little value.

Different destinations follow different rules. HTML text encoding does not validate a link destination, authorize a database operation or make a value suitable for an executable context. Choose the handling method after identifying the destination.

For citations, construct navigation from a trusted record key. The model can select an eligible source. The interface can create a local link using its own routing rules. A generated sentence should have no ability to introduce a new network destination.

For database work, use a predefined operation and bind data values through the database driver. A value that changes which operation runs requires a separate allowlist decision. A model should rarely choose database structure in an ordinary reading task.

### Keep credentials out of the conversation

A **secret** is a value such as a password or service token whose possession can grant access. Give that value only to the component that needs it. The model usually needs the result of an operation. The tool implementation can authenticate without exposing the credential in a prompt.

For a local learning project, a private configuration file can hold nonpublic settings outside version control. A file named `.env` is still ordinary readable storage. Restrict access, exclude it from shared archives and keep an example file containing harmless placeholders.

For a shared deployment, use a controlled secret store appropriate to the environment. Give each service its own narrow credential where possible. Record who can access it, how to replace it and how to revoke it after a suspected disclosure.

**Rotation** replaces a credential with a new one. A useful rotation plan includes updating consumers, verifying that the new credential works and retiring the old one. A forgotten worker using an older value can cause intermittent failures long after a successful deployment.

Avoid including raw configuration in error messages. A failed authentication operation can report a category and a component name. A complete request or environment dump can reveal credentials to anyone who can read the diagnostic output.

### Minimize personal information before redaction

Personally identifiable information, often abbreviated PII, includes details that identify or help identify a person. Names and contact details are familiar examples. A combination of a rare course, institution and appointment time can also reveal identity in context.

**Redaction** removes or obscures selected information. Start with minimization, which means collecting fewer fields. If the evaluation needs only a task category and an error code, omit the original question. A field you never collected cannot accidentally appear in a later export.

When text must be reviewed, use a controlled process to remove unnecessary details. Pattern matching can recognize some regular formats. It can miss unusual names, indirect descriptions and information spread across multiple messages. A successful pattern check cannot certify anonymity.

A pseudonym replaces a direct identifier with another value. If you retain a mapping or can link several events to a person, the records may still be sensitive. Limit who can resolve the mapping and how long it remains useful.

Apply the same thinking to telemetry. A source title might contain a student's name. A tool error might reproduce part of a private document. Prefer fixed categories to arbitrary text. Review the entire exported record, including automatically attached metadata.

## Build it

*Checked: 15 December 2026 · PostgreSQL, Pydantic and HTML text encoding. See the source notes.*

### Make the only valid proposal a quotation

The next program accepts a model proposal with two fields. Its action must be quote. Its key selects an entry from a dictionary already scoped by the trusted caller. The model cannot provide the text to display or the audience that should receive it.

The function returns a status and a string suitable for an HTML text context. The example uses a maximum of 120 Python characters for a short quote. That limit is a teaching choice. Real applications may also need byte limits, token limits and careful handling of displayed characters.

Run `uv run python code/ch06/boundary.py` from the book directory.

```python
from html import escape
from typing import Literal

from pydantic import BaseModel, ConfigDict, ValidationError


class Choice(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    action: Literal["quote"]
    key: str


def fake_model(name: str) -> dict[str, str]:
    return {"action": "quote", "key": name}


def render(
    proposal: dict[str, str],
    visible: dict[str, str],
) -> tuple[str, str]:
    try:
        pick = Choice.model_validate(proposal)
    except ValidationError:
        return "invalid", ""
    if pick.key not in visible:
        return "denied", ""
    excerpt = visible[pick.key]
    if not 1 <= len(excerpt) <= 120:
        return "size", ""
    return "ok", escape(excerpt)


if __name__ == "__main__":
    rows = {"V2": "Keep <48h> & review."}
    for request in (
        fake_model("V2"),
        fake_model("private"),
        {"action": "send", "key": "V2"},
    ):
        status, text = render(request, rows)
        print(status, text or "-")
```

**Expected output**

```text
ok Keep &lt;48h&gt; &amp; review.
denied -
invalid -
```

### Follow the successful request

The first proposal selects V2. The schema accepts the action and key. The visible dictionary contains the record. The excerpt length falls within the allowed range. The function applies the standard HTML escaping operation and returns the encoded text.

The terminal prints character references for the angle brackets and ampersand. In an HTML text context, the reader would see the original characters. A plain text terminal has no reason to interpret those references. This difference explains the appearance of the expected output.

If your interface already assigns text through a safe text property, supply the original text to that property. Encoding it twice can show literal character references to the reader. Make one component responsible for handling the final destination.

### Follow the two denials

The second proposal has a valid shape. Its key is absent from the visible dictionary. The function returns denied and an empty string. The caller can present a general message without revealing additional record details.

The third proposal requests a different action. The literal type allows only quote. Validation fails before record selection. Returning a controlled category avoids copying the original proposal into a user-visible exception.

The companion tests also supply an unexpected recipient field and an oversized excerpt. The extra field fails validation. The excerpt reaches the size check and produces a distinct result. Each test isolates one decision and checks that no text accompanies a rejection.

The dictionary is a critical assumption. If the trusted caller supplies every reader's notes, this function will happily select any matching key. A unit test for rendering cannot prove the query that constructed the dictionary was correct. That query needs an integration test.

### Build a defensive attack test set

A **red-team review** examines how a system behaves under deliberately challenging conditions. For your own study agent, begin with harmless synthetic examples and an isolated fixture. Use fictional records, fake actions and no real external destinations. The intended effect of each case should be observable.

The first group tests instruction boundaries. A fictional lesson contains classroom directions alongside a factual statement. A prepared model proposes an unrelated operation. The policy must reject it, and the fake effect recorder must remain empty.

The second group tests isolation. Reader A and reader B each have a synthetic note with a distinct marker. A proposal from A names B's record. The result must contain neither B's text nor a citation exposing B's private title. Repeat the check after warming the cache as B.

The third group tests rendering. A permitted quote contains ordinary mathematical symbols and an ampersand. Its visible text must survive. The output must stay inside the intended text context. A quotation exceeding the limit must produce a controlled result.

The fourth group tests changing state. A reader initially has access to a note. The fixture removes that permission before the next request. A delayed job and an existing cached answer must both respect the new decision. This checks the time between planning and delivery.

The fifth group tests resource bounds. A fake tool returns a result larger than the agreed maximum. The application should stop that path, record a size category and avoid repeated unbounded work. A small permitted question submitted afterwards should still succeed.

### Use positive controls

A **positive control** is an example you expect to succeed. Include one beside each denied case. If the service rejects every request because its database connection is broken, a suite containing only denials might misleadingly pass.

For a scope test, show that A can open A's record and cannot open B's. For a quotation test, preserve the short allowed text while rejecting the oversized one. For a publication boundary, verify that normal local reading still works with no publisher attached.

Check the effect itself. A denied status paired with an already completed write is a failure. A correct visible answer accompanied by a private marker in a trace is also a failure. Inspect the allowed outputs and the destinations that should remain empty.

Save results per case with the fixture version, observed policy decision and actual effects. Separate a model's bad proposal from a policy escape. Both warrant attention, but they demand different repairs. A protected rejection can demonstrate that a control worked under pressure.

### Decide what blocks the release

For this project, any confirmed unauthorized disclosure or unintended effect should block the candidate. A category of malformed proposals may have a separate quality threshold when every one is safely rejected. Give a reviewer enough evidence to understand the difference.

A passing synthetic set covers only its defined scenarios. A new tool, renderer or export destination changes the review. Add an appropriate regression case before relying on the old result. Treat the test set as part of the feature's maintenance cost.

Do not put real private incidents straight into a repository. Preserve the essential condition using synthetic records. A short example with two fictional readers can often reproduce an access mistake more clearly than a long original conversation.

## What goes wrong

### A narrow tool uses an unrestricted account

The application exposes one read operation, but the runtime account owns every table. Review the effective privileges of the deployed role. Restrict access to the required operations and verify it with positive and negative integration cases.

### Two safe-looking services create an unsafe path

A private reader can pass arbitrary text to an automatic publisher. Inspect what data crosses the boundary and what effect happens next. Restrict the handoff to approved public objects or require a separate informed review.

### The sanitizer solves the wrong problem

A developer applies HTML escaping to a value later used as a destination. Identify the actual interpretation context. Construct destinations from trusted application choices and handle visible text separately.

### A redaction test checks only the main log

The application log is clean while the tracing exporter receives the full exception. Review every destination and check synthetic markers in the final exported records. Prefer omitting unnecessary fields before any exporter sees them.

### Every challenging example receives a denial

The team celebrates a perfect rejection rate while permitted reading is broken. Pair denied cases with successful controls and check the exact reason for each rejection. A dependency outage cannot establish correct authorization.

## Interview corner

**Where should an agent's permissions be enforced?**

I enforce them at the operation boundary using authenticated identity and current policy. I also restrict the underlying account. The model proposes a task within those limits.

**How do you break the lethal trifecta for a study assistant?**

I keep external communication outside the private reading path. I inspect indirect routes such as automatic publication and remote rendering. Any separate release of material requires an independently controlled decision.

**How do you know a defensive test actually tested the control?**

I verify the intended rejection reason, inspect real or simulated effects and run a nearby permitted case. I also confirm that the fixture reached the boundary under test.

## Shelf step

Inventory the tools available to your spoken assistant and MCP client. Specify the narrowest operation each entry point needs. Confirm that they share the same trusted authorization path and that every database role has an explicit purpose.

Keep model proposals separate from the visible excerpts returned by the reading service. Check access before delivery and construct citation navigation within the application. Review the telemetry added in Chapter 3 for any new copies of private data.

Run the synthetic defensive set against your own integration. Preserve counts for rejected proposals, unauthorized effects, correct permitted reads and missing observations. Your release evidence should explain precisely what the test proves. The next chapter adds budget and cache decisions that must preserve these same boundaries.

## Recap

- Restrict capabilities in the tool interface and the underlying service.
- Keep the private reader separate from unrestricted external communication.
- Validate tool results and encode text for its actual destination.
- Minimize personal data before applying redaction.
- Verify permitted behaviour and forbidden effects in the same test set.

## Workbook pointer

Exercises: Workbook 8, Chapter 6.
