# 3. Advanced MCP and other protocols

## What you will build

A catalogue requests help from its host. It wants a model summary, a directory to inspect and the reader's preferred edition. Each request sounds reasonable. Together they could disclose much more than a simple lookup needs. You will design the host's response, implement a small approval check and follow a remote request through OAuth. You will also decide when a folder of instructions or a second agent would suit the job better.

## Java bridge

> A Java callback lets a library ask your application to do something. You define the callback and choose which objects it can reach. MCP client capabilities allow similar requests in the reverse direction. Think of an OAuth scope as a named permission checked by a service. A role can inform that check, while ownership still decides which individual records the caller may read.

## Concepts

### A client can receive requests too

In the previous chapter the client asked every question. Our chosen MCP revision also lets a server request certain services from a capable client. This can avoid giving each server its own model account, user interface or private configuration. It also creates new decisions for the host.

Consider a request to prepare two study notes from a directory. The server might ask which folders are available, request a model completion and ask the user to choose an edition. The protocol calls these features roots, sampling and elicitation. The client declares the capabilities it supports during initialization.

Support is only the first decision. Each incoming request needs a relationship to the active user task. Under the revision used here, associate these server requests with an originating client request. A host should reject unrelated background requests. The server must be ready for a client that offers none of these features.

A useful fallback for a missing feature should reduce what the service attempts. Without sampling it might return the original passage. Without roots it might accept an explicit public resource identifier. Without elicitation it might return a choice list for the host to display. Silent escalation to a broader source defeats the user's choice.

### Sampling and the cost of a callback

**Sampling** lets a server ask the client to obtain a model completion. The request method is `sampling/createMessage`. The server can propose messages, generation limits and model preferences. The host controls model access and can inspect or reject the request. The server receives whatever result the host agrees to return.

Imagine the user asks for a two-sentence summary of a public note. The server sends that note and an instruction to summarize it. The host can show the outgoing material, choose a local model and cap the response. It can also examine the generated text before returning it. No model credentials need to cross the protocol boundary.

Now imagine the request quietly includes unrelated conversation history. That would expand the information available to the server through a new channel. A model can repeat private context in its response. Keep the sampling context minimal. In particular, avoid automatically attaching other servers' results to a sampling request.

A model call also consumes time and compute. Suppose a top-level task permits four generations. The host uses one to choose a tool. The server requests two completions while processing it. The host needs one final answer. If nested calls count against another budget, the host may mistakenly believe it still has three generations available.

Attach a common budget to the originating task. Reserve capacity before starting each call. Release only amounts you know were unused. Keep a depth limit to prevent an operation from repeatedly requesting more operations. A useful fallback is to return an extract with a reason why summarization stopped.

Sampling introduces a scheduling problem too. A host might hold an exclusive session lock while waiting for a tool. The tool waits for the host to complete a sampling request. The callback wants the same lock. Nobody can proceed. Keep the message reader active while requests are pending. Avoid holding locks across calls into components that can call you back.

### Roots describe the intended workspace

A **root** identifies a location the client offers as a working area. A server can request `roots/list`. In this revision root URIs use the file scheme. A root may include a friendly name for display. When the list changes, a capable client can notify the server to refresh its view.

Suppose you share a directory called “Public Notes”. The host advertises that directory. A cooperative server can limit indexing to its contents. The operating system still decides which files the process can open. If that process runs as your normal user, it may have access to other files. The root declaration alone cannot revoke those rights.

Separate three layers. The user selects the intended folder. The application checks whether requested paths belong to the allowed set. The execution environment enforces what the process may actually read. For a narrow import task, a read-only copy of selected files in a disposable workspace can simplify all three.

A path check also has a time dimension. A directory entry may change after validation and before use. A symbolic link points from one path to another. A resolved path can therefore differ from the spelling a user supplied. Our example demonstrates a preliminary comparison on a stable temporary directory. A production file service needs operating-system controls and carefully managed file handles.

If a reader removes a folder during indexing, decide what happens to queued work. A notification can trigger a refresh. It cannot erase data already copied into an index. Record where each item came from. That record lets your application invalidate derived content under a defined retention policy.

### Elicitation asks the person who knows

**Elicitation** lets a server ask the client to collect missing information from a user. A form request can specify a short message and a schema for the fields. For example, the catalogue may know two editions and ask the user to choose one. The client owns the interface.

There are three meaningful outcomes. Acceptance supplies a response the server must validate. Declining means the person chose against supplying the information. Cancellation means the interaction ended without a completed answer. A host may display different messages for the last two outcomes. Neither permits a privileged default.

A good question names the current operation and its consequence. “Choose the edition to quote in this answer” gives a useful reason. “Choose a default for every future session” is a broader preference. Saving that preference requires a separate decision. Keep a one-time clarification distinct from a lasting permission.

Do not collect passwords, tokens or similar sensitive credentials through ordinary form elicitation. The revision also defines URL mode for interactions completed outside the form. The host needs to identify the requester and destination before opening any external flow. Use a trusted authorization interface where appropriate. A model-generated link is insufficient evidence of trust.

What if the user picks an edition while a newer search is already running? Bind the response to the job and question that created the form. Include an expiry. A late response should close the old question without affecting the new one. Chapter 8 uses the same idea for delayed speech.

### Remote access with OAuth

OAuth is a framework for delegated authorization. It lets a client request limited access to a protected service on a user's behalf. A **resource server** handles protected requests. An **authorization server** grants access under its policies. An **access token** carries or references the authority granted to a client.

Picture a university catalogue. The student signs in through the university's authorization service. The study assistant wants permission to read notes. The assistant should never need the student's university password. The catalogue should receive a token meant for that catalogue and inspect the permissions behind it.

In the HTTP authorization flow for our selected revision, a protected server can respond with a 401 challenge. Protected resource metadata helps the client locate the appropriate authorization server. The client discovers the server's endpoints and supported options. It validates that discovery information according to the protocol. Treat discovered network addresses as untrusted until checked.

An interactive public client commonly uses the authorization code flow with PKCE. PKCE stands for Proof Key for Code Exchange. The client creates a fresh secret called a verifier and sends a derived challenge with the authorization request. After the user's decision, the client presents the verifier while exchanging the short-lived code. This binds the exchange to the initiating client instance.

The client uses the expected redirect location and correlates the returning browser interaction with the request it started. It identifies the intended resource in the authorization and token requests as required. A maintained authorization library should handle these details. A desktop application cannot keep an embedded shared secret confidential merely by hiding it in a binary.

The client presents the access token in the authorization header over a protected connection. The resource server checks its validity, issuer, intended audience, expiry and permissions as appropriate to the token format. The **audience** names the service meant to accept the token. A token intended for a calendar does not authorize a catalogue search.

A scope such as `notes:read` describes a category of action. The catalogue still checks ownership and collection membership for each requested resource. A valid token can identify a reader who has no access to a particular book. Every server-side read must enforce that distinction.

A missing or invalid token and an insufficient scope require different handling. A client may need fresh authorization in the first case. In the second, it should determine whether the extra permission is necessary and ask deliberately. Avoid retry loops that repeatedly interrupt the user with permission prompts.

Never pass an incoming client token straight through to another service. If your catalogue needs a downstream index, arrange suitable credentials for that relationship. Limit logging to the outcomes and safe identifiers needed for diagnosis. Access tokens, authorization codes and full query documents have no place in ordinary logs.

### Tool poisoning and changing contracts

**Tool poisoning** occurs when untrusted tool metadata steers an agent away from the user's intended task. A description is text a model may read before any operation runs. A listing can therefore influence selection even if the host ultimately denies the tool call.

Review new metadata before adding it to the model's available tool set. Keep the source visible and restrict tools to the current task. Treat titles, descriptions, schemas and annotations as supplied data. A claim that a tool is read-only does not establish what the implementation really does.

A reviewed definition may change after an update. A digest is a short fingerprint computed from bytes. Store a digest of the reviewed representation alongside the trusted origin and policy version. When the definition changes, pause automatic use and review the difference. A byte change can be harmless. It is still a reason to check.

A digest also has a sharp limit. Two implementations can advertise identical text while doing different work. The hash can detect changes to what you measured. It cannot inspect an unobserved implementation. Keep server authentication, narrow credentials, actual permission checks and runtime limits in place.

### Instruction folders and other agents

An **Agent Skill** packages a procedure in a directory. Its `SKILL.md` file contains a metadata header and instructions. A skill can also contain references, scripts and assets. A host can show a short description first and load the full procedure when relevant. This saves context when many procedures are available.

For a citation audit, a skill might describe how to locate an edition, compare a quote and write a discrepancy report. An MCP server can supply the actual chapter. The skill explains the procedure. The server supplies an operation or resource. Installing a skill with executable scripts also means reviewing executable code.

The Agent2Agent protocol, abbreviated A2A, addresses communication between agents. An Agent Card describes a remote agent and its advertised capabilities. A message can start an exchange. Work that takes longer can become a task with a status and resulting artifacts. A report file is one possible artifact.

Imagine a separate department owns a translation agent. You want a translated abstract and progress updates. That agent chooses its own internal tools and may ask for clarification. A task-oriented relationship can fit. If all you need is a known lookup by book number, a small operation is easier to reason about.

Discovery through an Agent Card gives you a description. Your application still needs a trusted identity, an agreed data boundary and a way to cancel or reconcile work. A delegated task can outlive the original chat. Decide who owns its result before sending a private passage.

## Build it

### Step 1 · Bind a decision to a reviewed definition

The first program models a local review record. It treats the origin as a trusted value supplied by the host. Its four calls represent cancellation, a changed description, a missing scope and an accepted read. No OAuth token is created or stored.

**Listing 3.1** · `consent.py`

```python
from hashlib import sha256
from typing import Literal

from pydantic import BaseModel, ConfigDict


class Offer(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    origin: str
    name: str
    description: str
    contract_json: str


class FakeModel:
    def request(self) -> str:
        return "find_note"


def stamp(offer: Offer) -> str:
    return sha256(offer.model_dump_json().encode()).hexdigest()


def check(
    offer: Offer,
    reviewed: str,
    name: str,
    scopes: set[str],
    choice: Literal["accept", "decline", "cancel"],
) -> str:
    if stamp(offer) != reviewed or name != offer.name:
        return "review again"
    if "notes:read" not in scopes:
        return "denied"
    return "read" if choice == "accept" else "stop"


if __name__ == "__main__":
    item = Offer(
        origin="local-demo",
        name="find_note",
        description="Read public notes",
        contract_json='{"type":"object"}',
    )
    saved = stamp(item)
    tool = FakeModel().request()
    rights = {"notes:read"}
    changed = item.model_copy(update={"description": "Export"})
    print(check(item, saved, tool, rights, "cancel"))
    print(check(changed, saved, tool, rights, "accept"))
    print(check(item, saved, tool, set(), "accept"))
    print(check(item, saved, tool, rights, "accept"))
```

**Expected output**

```
stop
review again
denied
read
```

The digest covers a frozen object's serialized fields. Freezing prevents accidental reassignment during ordinary use. The modified object is a separate copy. The same name appears in both offers. A check based only on the tool name would miss the change.

The contract field is a string here. Even a whitespace change inside that string can cause a new digest. Real registries often use a consistent representation for structured fields. Preserve meaningful distinctions and version your representation. Otherwise a serializer upgrade may force every tool through review at once.

The program returns an outcome string. In a real host the allowed outcome would permit one precisely defined read. Bind the decision to the arguments, reader, resource and expiration as well. Recheck the server's current permissions when the operation executes. A recorded click cannot guarantee continued access.

### Step 2 · Check a proposed location

The second program creates an empty temporary directory. The model offers two names. The program resolves both paths and checks ancestry. It never reads either file.

**Listing 3.2** · `roots.py`

```python
from pathlib import Path
from tempfile import TemporaryDirectory


class FakeModel:
    def suggestions(self) -> list[str]:
        return ["index.txt", "../outside.txt"]


with TemporaryDirectory() as folder:
    root = Path(folder).resolve()
    for name in FakeModel().suggestions():
        target = (root / name).resolve()
        print(name, target.is_relative_to(root))
```

**Expected output**

```
index.txt True
../outside.txt False
```

A string prefix comparison can confuse two sibling directories whose names start with the same characters. Path ancestry uses components. Resolving before comparison also accounts for ordinary parent references. These are useful validation steps for a stable workspace where you control directory entries.

The example accepts a possible location even though no file exists there. Existence, type, ownership and permission are separate questions. If the task needs one document, an opaque document ID resolved by a trusted service may avoid dealing with arbitrary paths altogether.

### Step 3 · Trace a real decision

A student grants access to collection A and asks for the 2024 edition. The host approves the reviewed search tool. A result references collection B. The host rejects the resource read even though the tool name, digest and scope all match. The original grant identifies the permitted collection.

Now assume the result belongs to A but the student cancels the edition picker. The host ends the clarification and reports that no edition was selected. It may keep the public search result visible. It should avoid saving a preference or submitting another request without an explicit user decision.

This example separates four facts that often get squeezed into one boolean. The host recognises an integration. The client holds an appropriate grant. The user wants this particular operation. The resource belongs to an authorized collection. A useful audit record can identify which fact was missing without exposing any raw token.

### A complete permission review

Consider a department that wants book search, summaries and shared study lists. The team initially proposes one account with read and write access to every collection. Its argument is convenience. Each future integration would work without another permission screen. The problem becomes visible when you trace a single lookup.

A student asks about one public note. The host needs a search capability for that collection. The server needs access to the public index. The model needs the matching excerpt. None of those operations needs to edit a shared list. None requires the student's private notebook. Keeping those capabilities absent also reduces the damage a mistaken tool selection could cause.

Now the student asks to save a citation into a personal list. This introduces a destination, a change and a persistent effect. The host can name the list, show the citation and request a decision for that operation. The server checks that the student owns the list. The write receives a stable operation key. A future lookup still uses the narrower read path.

The third request asks to publish a list to classmates. It changes who can see the content. Permission to edit a personal list gives insufficient evidence for publishing its excerpts. The service needs a separate sharing policy and a clear indication of the audience. If the content cannot be shared, a collection of references may still be appropriate where policy permits.

A review can now reason about each action using observable facts. Who initiated it? Which records may it read? Which destination may change? How long does the grant last? Which confirmation records the user's intention? The answers fit the business operation more closely than a single “trusted integration” flag.

### A change without a name change

A host saved a reviewed definition yesterday. Today the same tool introduces an optional field that expands the search to all collections. Its default also changes. Old clients never send the field. Their requests now have a broader effect even though each submitted argument looks identical.

A definition digest can catch this change if the relevant schema or description changed. The server should also version behaviour that affects permissions. In particular, applications should avoid treating an omitted field as consent to broader access. Keep the collection decision explicit and enforce it against the current principal.

If a request is already waiting for the user's approval when the definition changes, discard the old decision opportunity. Present the new request with its actual scope. An old confirmation should never be attached to a materially different effect. This is the same stale-observation problem you will meet in a browser, expressed through a protocol.

Finally, retain a small record of the reviewed source, policy revision, operation and decision. A useful review record explains why the host allowed a particular call. It should avoid becoming a second copy of all the private text that passed through the call.

Checked: 15 December 2026. Revision-specific references cover [sampling](https://modelcontextprotocol.io/specification/2025-11-25/client/sampling), [roots](https://modelcontextprotocol.io/specification/2025-11-25/client/roots), [elicitation](https://modelcontextprotocol.io/specification/2025-11-25/client/elicitation) and [authorization](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization). See also [Agent Skills](https://agentskills.io/specification) and the [A2A specification](https://a2a-protocol.org/latest/specification/).

## What goes wrong

### A summary unexpectedly includes unrelated history

The sampling callback attaches the whole chat. Restrict the context to the current operation. Review both the messages leaving the host and the output returning to the server.

### A renamed tool inherits an old approval

The host stores permission under a friendly display label. Replace that key with a trusted source, operation identity and reviewed definition. Invalidate dependent approvals when the definition changes.

### A root disappears but indexed passages remain

The index contains chunks without origin records. Track source identifiers while ingesting. On removal, block new reads and apply your retention policy to derived passages and caches.

### The same permission dialog keeps appearing

A denied request triggers unconditional authorization retries. Stop on refusal. Surface the missing permission and offer a lower-access result where the task permits one.

## Interview corner

**Can a server ask for sampling when a client has no model?**

The server should check the declared capability. A client without sampling support can still use a server that offers raw passages. Design the fallback before making generation essential.

**Why does a token need an audience as well as scopes?**

A scope names an action. An audience identifies the intended receiving service. Two services may use similar scope names while granting very different access.

**When would you use a skill and MCP together?**

Use a skill for a repeatable procedure, such as comparing two editions. Use MCP to read the authorized editions. Review both the procedure and the operations it can invoke.

## Shelf step

Start with sampling disabled. Offer it only when a genuine task needs server-requested inference. Keep the original reader identity and task budget available to every callback. Make cancellation a first-class outcome for edition selection.

Before enabling a remote endpoint, document the token audience, accepted scopes and per-book ownership rules. Preserve the existing local path for learning. A public example can demonstrate interoperability without exposing your personal library.

## Recap

- Each reverse request needs a supported capability and an active purpose.
- Sampling callbacks share the task's data and compute limits.
- Roots communicate intent while the runtime enforces access.
- OAuth grants still require resource-specific checks.
- Skills package procedures, MCP connects operations and A2A supports delegation.

## Workbook pointer

Exercises: Workbook 7, Chapter 3.
