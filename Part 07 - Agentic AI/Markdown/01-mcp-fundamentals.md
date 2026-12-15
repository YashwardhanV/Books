# 1. MCP fundamentals

## What you will build

A student asks a desktop assistant, “Where did I read about checkpoints?” Your Python search function already knows the answer. The assistant has never heard of that function. You will follow the conversation that lets the assistant discover it and request evidence. Then you will build two small parts of the conversation by hand. One decides when the connection is ready. The other keeps two replies from reaching the wrong reader. These are useful debugging tools whenever an integration looks connected but returns nothing.

## Java bridge

> Think of a Java application using two JDBC connections. The application owns the user's task. Each connection speaks to one database. A driver handles the details of exchanging messages. SQL still determines what work the database does. With MCP, the application owns the interaction and a client manages each server connection. The server publishes operations and content. There is no universal query language. Each server describes its own contract.

## Concepts

### Who picks up the question?

Imagine that your reading app has a search box and a button marked “Explain with sources”. You press it after reading a paragraph about recovering from failures. Three things must happen before the app can give a useful answer. Someone must understand what you meant. Someone must decide which books the app may consult. Someone must look up the words and preserve their location.

Those jobs can live in one program. In Part 6, your loop could call a Python function directly. You controlled its import path, its argument names and its return type. Now a second application wants the same search. It might run in another language. You could write another adapter for every combination of application and search service. Each adapter would need a way to discover available functions, report failures and handle changes.

The Model Context Protocol, or MCP, defines a shared vocabulary for these exchanges. It gives both sides rules for announcing features, describing operations and exchanging messages. You still supply the meaning of a good search. A server that returns the wrong chapter can follow every protocol rule perfectly.

The **host** is the application that faces the user. It might be a desktop assistant or your own study interface. It decides which servers to trust, what information to send and when to ask you for permission. It may call a language model. A model can suggest a tool, but the host controls whether that proposal leaves the process.

A **client** is the host's protocol component for one server relationship. It tracks initialization, sends requests and connects replies with their callers. A host that uses both a catalogue and a calendar normally manages two clients. One client's successful initialization says nothing about the other's readiness.

A **server** provides some combination of operations, content and reusable instructions. The term describes a role. A server can be a short Python process running beside your editor. It can also be a shared service on a network. Neither arrangement requires a model inside the server.

Suppose both servers offer a tool called `search`. A careless host builds one dictionary keyed by tool name. The calendar registration replaces the catalogue entry. Now the reader's question goes to the wrong place. A better host keeps the connection identity alongside the tool name. It can display “Books / search” while retaining the original wire name. That distinction also matters when the user approves one source.

### Three ways to offer the same chapter

An MCP **primitive** is a basic kind of thing a participant makes available. The server has three particularly useful ones. Choose between them by asking who should initiate the interaction and what the result represents.

| Primitive | Typical control | Example |
|:--|:--|:--|
| Tool | Model proposes | Find a phrase |
| Resource | App selects | Read chapter 7 |
| Prompt | User selects | Explain a passage |

A **tool** is an operation with named inputs. Its description tells the host when it might help. An input schema describes the shape of acceptable arguments. For example, a phrase might require a string and a limit might require an integer between one and five. The host can present these requirements to a model. The server still validates every request.

A **resource** is addressable content. A uniform resource identifier, or URI, names it. In this book `book://notes/c7` means chapter seven in a tiny collection. The identifier belongs to our application. It does not imply that a browser can open it. The host asks the appropriate server to read it. A resource template can describe a family of addresses when listing every possible chapter would be expensive.

A **prompt** is a reusable set of messages. A teacher might publish a prompt that asks for a one-paragraph explanation with one citation. The host can show it in a menu. Fetching the prompt gives the host messages it can inspect. The host decides whether to use them. Fetching alone spends no inference tokens unless the implementation independently calls a model.

A common first design publishes a single tool called `ask_anything`. It accepts a question and returns a polished answer. This hides the evidence selection inside the server. A host that wants to show the original passage must parse prose or ask again. Separate search and read operations make that choice visible. A student can open a cited passage even if the generated summary is unconvincing.

The split also helps with cost. Suppose a chapter contains 9,000 tokens, the units a model processes. A search returns three passages of 120 tokens each. Giving the model those passages uses 360 content tokens before metadata. Sending the whole chapter uses 25 times as many. A resource can remain available to the reader without entering every model request.

### What travels between the two programs?

A **transport** carries messages. The protocol revision used here defines standard input and output, known as stdio, and Streamable HTTP. Both can carry the same logical tool request. Their operational problems differ.

With stdio the client launches the server as a child process. It writes messages to the child's standard input. The server writes protocol messages to standard output. Each message occupies a line of UTF-8 text. An actual newline inside a JSON string must be escaped. Diagnostic output belongs on standard error. One cheerful startup banner on standard output can break a correct server.

The host must know which executable to start and which arguments to supply. Its working directory can differ from your terminal's. Its environment may lack your virtual environment or language settings. Use a known interpreter and absolute paths. Pass only the settings that the server needs. Launching a child process does not grant it a separate user identity.

Streamable HTTP places the server behind an HTTP endpoint. The client sends a message with a POST request. A request may receive a single JSON response or a stream of events. Server-sent events, abbreviated SSE, carry successive pieces of text over an open HTTP response. Depending on the server, a GET can open another stream for server messages. A server may decline that GET with method status 405.

A successful notification can receive HTTP 202 with an empty body. That status means the transport accepted the notification. Your code should avoid parsing an empty body as JSON. In another exchange, HTTP 200 can carry a tool result that describes failure. Keep the HTTP outcome, protocol outcome and business outcome separate.

Some servers issue a session identifier during initialization. Where required, the client includes it on later requests. It also sends the negotiated protocol version on subsequent HTTP requests in this revision. Treat session identifiers as sensitive. They identify conversational state. They do not establish a user's rights to a book.

Use stdio for a local demonstration with one host and a known executable. Consider HTTP when several machines need one maintained service. Then budget for authentication, encrypted transport, origin checks, request limits and connection cleanup. Even a local HTTP service should bind narrowly and validate incoming origins. A web page can cause traffic to local services.

### A conversation with a beginning and an end

The examples deliberately use the **2025-11-25** protocol revision. A revision fixes the vocabulary both sides expect. You will see different lifecycle rules in other revisions. Start a diagnosis by identifying the contract your software actually uses.

The client first sends `initialize`. It proposes a version and describes its own capabilities and implementation. The server returns its chosen version, capabilities and implementation information. If the proposed version works, the server returns that version. Otherwise it can offer another version it supports. A client that cannot support the chosen version should disconnect.

A **capability** announces support for a family of operations. A server might advertise tools and resources while omitting prompts. A client might support roots while declining sampling. The two lists describe different directions of communication. Taking the intersection of their names would lose useful information.

Once the client accepts the response, it sends `notifications/initialized`. Ordinary work can now begin. During startup there are limited exceptions, such as ping. Our first program models only ordinary discovery. It deliberately waits until the notification has been sent.

The client can request `tools/list` to obtain descriptions. If a result includes a continuation cursor, the next request uses that value. A cursor is an opaque bookmark. The client must preserve it exactly. It cannot assume that the second page starts at item twenty.

A tool list can change. A server supporting list changes can send `notifications/tools/list_changed`. The client then refreshes its view. The notification does not contain approval for a new tool. A previously reviewed description may also have changed. Chapter 3 returns to that problem.

At shutdown, the host stops accepting new requests and deals with unfinished ones. For stdio it closes the child's input and allows a bounded time for exit. For a supported HTTP session it can request termination with DELETE. A transport closing does not prove that earlier work was undone. A write that lost its response may already have committed.

### Reading a trace without guessing

MCP uses JSON-RPC 2.0, a convention for requesting operations with JSON objects. A request carries a method and an identifier. Its response carries that identifier and either a result or an error. A notification carries no request identifier and expects no JSON-RPC reply. The method tells you what was requested. The identifier tells you which waiting operation owns a response.

Consider an assistant with two open tabs. Tab A asks for an index and gets request 10. Tab B asks for a chapter and gets request 11. The index requires a database query. The chapter is cached. If reply 11 arrives first, a queue that always wakes the oldest caller gives the chapter to tab A.

A pending-request map fixes that problem. The client records who owns each identifier before sending the request. On receipt, it removes and completes the matching entry. A reply with an unknown identifier deserves a diagnostic. It could be late, duplicated or associated with a connection that has already been replaced. Never give it to the closest remaining caller.

There are several kinds of identity here. The session identifies a protocol relationship. The request identifier pairs two messages. A resource URI names content. An application job identifier names work that may span many requests. Keeping those identities separate will make crash recovery much easier in Chapter 7.

## Build it

### Step 1 · Represent readiness

Open `code/ch01`. The first listing models the host's decision before it asks the client to discover a feature. A fake model is a predictable substitute for a language model. It always proposes the same method. This makes the host's behaviour visible across several connection states.

Pydantic reads the type declarations on `Plan` and validates the supplied data. A `Literal` narrows a value to the named alternatives. The extra-field rule rejects an unexpected field. These checks limit the shape of the proposal. The dispatcher separately checks whether the requested feature exists.

**Listing 1.1** · `handshake.py`

```python
from typing import Literal

from pydantic import BaseModel, ConfigDict


class Plan(BaseModel):
    model_config = ConfigDict(extra="forbid")
    method: Literal["tools/list", "resources/list"]


class FakeModel:
    def plan(self) -> Plan:
        return Plan(method="tools/list")


def dispatch(
    events: list[str], features: set[str], plan: Plan
) -> str:
    if events != ["initialize", "result", "initialized"]:
        return "wait"
    if plan.method.split("/")[0] not in features:
        return "unavailable"
    return plan.method


if __name__ == "__main__":
    history = ["initialize", "result"]
    proposal = FakeModel().plan()
    print(dispatch(history, {"tools"}, proposal))
    history.append("initialized")
    print(dispatch(history, {"resources"}, proposal))
    print(dispatch(history, {"tools"}, proposal))
```

**Expected output**

```
wait
unavailable
tools/list
```

The first call finds a response but no initialized notification. The second finds a ready connection with resources only. The last finds both readiness and tool support. Every line uses the same proposal. Changing the model would add noise to this test.

The list of events is deliberately short. A real client must also validate the version, parse errors, handle timeouts and track connection closure. It should maintain a state variable instead of comparing its entire lifetime history with three strings. The list lets you see exactly which event separates the first and second calls.

Notice that the host could perform discovery without asking a model. Many hosts do. The fake represents an incoming wish for a feature. The connection rules stay the same whether that wish came from a user, a model or startup code.

### Step 2 · Match replies under reordering

The second program constructs three synthetic reply lines. The empty contents array keeps attention on routing. In the first two lines, the server completes the chapter before the index. In the third, the chapter response appears again. No files or network services are involved.

**Listing 1.2** · `replies.py`

```python
import json


class FakeModel:
    def requests(self) -> dict[int, str]:
        return {10: "index", 11: "chapter"}


pending = FakeModel().requests()
for number in [11, 10, 11]:
    line = json.dumps(
        {"jsonrpc": "2.0", "id": number, "result": {"contents": []}}
    )
    reply = json.loads(line)
    print(reply["id"], pending.pop(reply["id"], "late"))
```

**Expected output**

```
11 chapter
10 index
11 late
```

The dictionary's `pop` retrieves and removes the matching entry in one operation. Its second argument supplies a fallback for missing keys. The output shows that request 11 can finish before request 10. The duplicate has no owner. In a real client, record the event and leave every remaining caller untouched.

This program constructs Python integers on both sides. JSON also permits string request identifiers in this protocol. The number 11 and the string “11” are distinct. Converting every identifier to text can collapse them. A client that generates its own identifiers can choose one type consistently. It still needs to preserve identifiers supplied by the other direction.

### Step 3 · Diagnose a slow launch

Here is a worked trace from an imaginary host. At 0 milliseconds it launches the server. At 210 milliseconds it sends initialization. At 240 milliseconds the response arrives. At 245 milliseconds the notification leaves. Discovery completes at 265 milliseconds. A tool call returns at 1,385 milliseconds.

The startup interval accounts for 210 milliseconds. Negotiation and discovery add 55. The operation takes 1,120. Cutting startup in half saves 105 milliseconds on a cold request. Reducing operation time by half saves 560 on every similar request. A user reporting slow searches needs a different investigation from someone reporting a missing tool list.

Now imagine the trace ends at 210 milliseconds. The host has sent a valid request and received no parseable response. Start with the executable path, the child's exit status and its diagnostic stream. There is little value in tuning search ranking before discovery has even begun.

### Read a request in both directions

A practical way to read a protocol log is to reconstruct one interaction without looking at the assistant's final prose. Imagine the host has a catalogue connection called Books. The user asks for the checkpoint definition. The host sends an initialization request with ID 1. The selected protocol version matches. The capabilities include tools and resources.

The next outgoing line carries the initialized notification. It has no ID. The host sends request 2 for the list of tools. The response describes one operation called `find_note`. Its input schema names a required string field called `query`. At this point the host knows which operation exists. No chapter has been searched yet.

Request 3 uses method `tools/call`. Inside its parameters, the name identifies `find_note`. The arguments object supplies `query` with the value “checkpoint”. The distinction between method and tool name matters. A second tool such as `lookup_title` would still travel through `tools/call`. A log that records only methods cannot tell you which operation ran.

Response 3 contains a successful tool result. One field holds the structured hit. The host now knows a candidate quotation and its address. Request 4 names `resources/read` and supplies the URI. Its response contains the text that the host checks before showing the citation. The student sees one answer after four requests and one notification.

Now insert a second tab. While request 3 is pending, the new tab asks for the same note through another connection. That client may also have a request numbered 3. A centralized log needs the connection identity and direction alongside the request ID. Otherwise two legitimate conversations can appear to share one response.

An existing session can often reuse negotiation and discovery. On a repeat lookup, the host may need only a tool call and a resource read. If a trace has two requests instead of four, check the connection lifetime before concluding that startup was skipped incorrectly.

### One failed operation, three different repairs

First imagine an HTTP gateway rejects the connection before the server sees the request. The trace has a transport-level failure and no tool result. Check endpoint access and service availability. The language model has no useful information to add at this point.

Next imagine the client sends a malformed request to a reachable endpoint. The server can return a JSON-RPC error. The client needs to repair its request construction. Sending the same malformed object three more times wastes the user's time.

Finally imagine a valid lookup reaches a working tool and that tool reports a temporary index problem. The client can receive an ordinary protocol result with a tool error flag. A resource-specific retry may help if policy allows it. A user-facing message should say that the index could not be checked.

Keeping these cases apart gives you a practical debugging order. Establish that the programs can communicate. Check the shape and ownership of the messages. Confirm the domain operation and inspect its evidence. Only then investigate how the model turned that evidence into prose.

Checked: 15 December 2026. The [lifecycle](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle), [transports](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports) and [tool contract](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) describe the revision used here.

## What goes wrong

### The terminal works but the host disconnects

A server prints “Ready” before its first JSON object. A human appreciates the message. A protocol parser sees malformed input. Move diagnostic output to standard error. Launch through the same interpreter as the host and inspect the first received line.

### The catalogue appears empty for some clients

A small client stops at the first discovery page. Its filter removes all tools on that page. The next page contains the matching operation. Follow the continuation cursor until it disappears. Bound the number of pages and detect repeated cursors so discovery cannot run forever.

### A valid request reaches the wrong server

The UI displays a friendly tool name without its origin. Two integrations share that name. Keep the trusted connection identifier in the selection and approval records. Show the source to the user before sending any private query.

### A retry creates a second item

The application loses the reply to a creation request. It generates a fresh protocol identifier and submits the same change. Both requests succeed. Give the business operation a stable identity and make the destination recognise repeated submissions. When that is impossible, inspect the outcome before another attempt.

## Interview corner

**Can an MCP server run without an LLM?**

Yes. An ordinary program can expose a catalogue, a calculator or project documents. A host can discover and call those operations directly. The model is one possible decision maker inside the application.

**Why negotiate before listing tools?**

The client needs a compatible protocol revision and the server's advertised capabilities. Initialization also gives the server information about the client. A feature announced by either side still requires appropriate authorization.

**When would you return a resource instead of more text?**

When content has a useful identity and the reader may need it independently. A search can return a short excerpt and a stable URI. The host reads the larger resource only when needed.

## Shelf step

Draw the boundary around the search operation you already own. Keep authentication, book selection and citation validation in your existing service. Give the adapter a narrow way to request a phrase and receive a passage with a source identifier. Keep the database connection and model credentials inside their existing owners.

Write down which part of your application decides that a book belongs to the current reader. That decision must still happen when a new client connects. Begin with a public fixture so a mistake exposes no private data. The next chapter replaces the simulated exchange with two Python processes.

## Recap

- The host owns user intent and permission decisions.
- Each client tracks a particular server relationship.
- Tools perform operations, resources name content and prompts supply messages.
- Initialization establishes a compatible conversation before ordinary work.
- Matching replies by identifier keeps concurrent requests separate.

## Workbook pointer

Exercises: Workbook 7, Chapter 1.
