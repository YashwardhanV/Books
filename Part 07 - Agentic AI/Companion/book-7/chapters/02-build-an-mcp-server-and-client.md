# 2. Build an MCP server and client

## What you will build

You will publish one searchable note, one readable chapter and one reusable prompt. A Python client will start the server, discover a tool, use it and check the returned quotation. You will also see how to register the same demonstration with a desktop assistant. The small catalogue makes every answer easy to inspect. Later you can put your own retrieval service behind this boundary without teaching each client how your database works.

## Java bridge

> A Spring controller receives a request, calls a service and returns a data transfer object. FastMCP decorators play a similar registration role. Python type hints and Pydantic models help describe the public contract. Your existing search service still owns ranking and permissions. The asynchronous client uses nested context managers. Think of Java's try-with-resources, with an opportunity to wait during setup and cleanup.

## Concepts

### Start with the evidence you want to display

A student asks, “How does the text define a checkpoint?” A weak integration returns one sentence with a citation that looks plausible. A useful integration lets the student open that citation. A particularly useful one can tell when the returned sentence no longer appears at that address.

Work backwards from the reading screen. It needs a quotation and an address. It may later need the document title, edition, page or paragraph. For the first build, choose the smallest object that can demonstrate the relationship. We will call it a `Hit`. It contains a URI and a quote.

The note says “A checkpoint records completed work.” That definition is intentionally short. We can ask a harder question later, such as whether a recorded checkpoint guarantees exactly one external action. The sentence would be genuine evidence about completed work. It would provide insufficient evidence for that stronger claim. Keep **quotation fidelity** separate from **answer support**. One asks whether the words exist. The other asks whether those words justify the conclusion.

In a real collection, a URI also needs a policy for revisions. Suppose your address names the current chapter. At 09:00 search returns an excerpt. At 09:01 you import a revised chapter. At 09:02 the student opens the link. Both services behaved correctly. The link now leads to text that never contained the quotation.

One solution gives each edition an immutable identifier. Another includes a source revision in the result and checks it during reading. A third stores a small, authorized snapshot with the citation. Each option creates storage and deletion responsibilities. Start with an immutable teaching fixture. Make the revision policy explicit before moving to personal books.

### How a Python function becomes a tool

An SDK is a software development kit. It bundles code for speaking a protocol and handling common tasks. This chapter uses FastMCP from the official Python package `mcp`, pinned to 1.29.0. The import path matters because similarly named packages can expose different interfaces. Use the included project lock when repeating the examples.

A decorator such as `@api.tool()` receives a function when Python loads the module. The SDK can inspect the function's name, documentation and annotations. It uses that information to describe the operation to clients. When an incoming call names the operation, the SDK validates arguments and invokes the function.

The type annotation `str` tells the schema that the query is text. The field constraints add a minimum and maximum length. They cannot express everything that makes a query useful. A single space meets a minimum length of one. Stripping whitespace inside the function catches that case. This also prevents an empty substring from matching every note.

The return type gives the SDK a model for structured output. A client reading structured data avoids extracting a URI from a sentence. A human can still see a textual representation through clients that render content blocks. Clients should know which representation they require and how to respond if it is absent.

A **content block** is a typed piece of a response. Text and embedded resources are examples. A tool can return several blocks. A resource read also has a collection of contents. The compact client here expects one text item because the server publishes exactly one. A general reader needs explicit handling for empty results, multiple parts, binary data and unsupported types.

### Choose a search contract someone else can implement

Imagine you are writing a client in Java. You know nothing about the Python method underneath. Which details would let you call it correctly? You need the operation name, the input field, limits, output shape and meaning of a miss. You need to know whether invoking it modifies data. You also need to understand whether the quote is verbatim.

The description in the demonstration says it looks up one phrase in public notes. This tells the host when the operation is relevant. Avoid instructions that try to govern unrelated host behaviour. A search tool should never need the host to reveal previous messages or change the user's general preferences.

The demonstration treats a miss as a failed operation and maps that to a neutral message. Another reasonable design returns a successful result containing an empty list. For a general search interface, the latter is often clearer. A successful query can legitimately have zero hits. A service outage needs a different response because a retry might help.

Choose your failure semantics early. A host that interprets every failure as an invitation to try again can send the same empty query many times. A host that treats a temporary outage as proof of absence can tell the student that a passage does not exist. The user needs a truthful distinction between “I found nothing” and “I could not check”.

### The process boundary is real

The server and client happen to use Python. They run in different processes with separate memory. The client imports the definition of `Hit` and the expected address. It cannot reach into the running child's memory to read the note. Its call and resource read travel through protocol messages.

Putting a shared class in the server file is convenient for a two-file example. It also means importing that file runs decorator registration in the client. The main guard keeps it from launching a second server. In a larger project, move shared contracts into a dependency-light module. Independent clients can generate or maintain their own types from published schemas.

An asynchronous context manager enters a scope with `async with`. The outer scope owns the transport and child process. The inner scope owns the protocol session. Python exits the inner scope first. This lets the session close before the streams disappear. Exception paths also run cleanup.

The outer timeout is a teaching choice. It limits a single demonstration that includes a cold Python startup. It does not promise an immediate exit from every operating system failure. A service should measure startup, discovery, search and resource reads separately. That information tells you whether to warm a process, cache discovery or investigate the database.

## Build it

### Step 1 · Publish the catalogue

In the companion, open `code/ch02`. Keep both files together. The catalogue uses a fixed URI and text so every client receives the same public evidence. The tool strips surrounding spaces and uses `casefold` for case-insensitive comparison. The returned quote keeps the original spelling.

**Listing 2.1** · `catalogue.py`

```python
from mcp.server.fastmcp import FastMCP
from pydantic import BaseModel, Field

api = FastMCP("Reading room", log_level="ERROR")
KEY = "book://notes/c7"
TEXT = "A checkpoint records completed work."


class Hit(BaseModel):
    uri: str
    quote: str


@api.tool()
def find_note(
    query: str = Field(min_length=1, max_length=60),
) -> Hit:
    """Look up one phrase in the public demo notes."""
    term = query.strip().casefold()
    if not term or term not in TEXT.casefold():
        raise ValueError("No matching note")
    return Hit(uri=KEY, quote=TEXT)


@api.resource(KEY)
def chapter() -> str:
    return TEXT


@api.prompt()
def explain() -> str:
    return "Explain the note and cite its URI."


if __name__ == "__main__":
    api.run(transport="stdio")
```

**Expected behaviour**

No standard output until the client sends a request. The reader below starts the server and verifies its reply.

The server waits for messages when run by itself. Its normal startup is silent on standard output. The next listing starts and stops it for you. Any diagnostic warnings on standard error belong to the runtime and can vary with the environment.

Read the three registrations separately. The tool accepts a question fragment. The resource returns the original note even if no search has happened. The prompt supplies reusable guidance. A client can use one without fetching the others. This is why a host with limited prompt support can still demonstrate the central search workflow.

There is a subtle benefit to returning the original text after a case-insensitive comparison. Some transformations change character counts. A match position inside a transformed string may point at the wrong place in the original. Returning the complete short note avoids that problem. A full search engine needs an offset mapping or a reliable way to recover original spans.

### Step 2 · Connect an existing assistant

**Runs on your machine.** The following optional path uses the local-server configuration described in the MCP desktop guide. Use only the public fixture. A local server says where the operation runs. Your assistant may send its prompt and results to an external service. The Python client below needs no account or hosted model.

Start with the companion project synchronized through uv. Locate the environment's Python executable. On a typical Linux or macOS installation, it is inside `book-7/.venv/bin`. Windows normally places it under `book-7/.venv/Scripts`. Resolve the complete path to `catalogue.py` as well.

For Claude Desktop, open the developer settings and choose the configuration editor described in the linked guide. Preserve any entries already present. Inside the top-level `mcpServers` object, add an entry named `reading-room`. Its `command` value is the absolute path to the environment's Python executable. Its `args` value is an array containing the absolute script path as a single string.

The companion includes a configuration printer. From the project directory, `uv run python desktop_config.py` prints an example using your own paths. It changes no settings. Copy the entry into the appropriate object. JSON requires escaping backslashes on Windows. The printer handles those details and preserves spaces inside a path.

Fully restart the desktop application if required by your host. Inspect the tools it reports before submitting a question. Look for the phrase lookup operation under the expected server name. Ask it to find “checkpoint” in the public notes and show the source. Approve only the expected read when prompted.

The minimum success signal is a call to `find_note` with the expected phrase and a result containing the known source. Some hosts present tools but hide resources. Others render a URI as text. Record which surface your host supports. The next client explicitly reads the resource so you can distinguish host presentation from a broken resource handler.

If the host cannot start the process, compare its diagnostics with your terminal environment. A shell alias such as “python” can resolve differently in a graphical application. A global uv installation may also be absent from its search path. The absolute interpreter path removes both dependencies for this fixture.

### Step 3 · Write the client

The client uses `sys.executable` so its child runs under the same interpreter. It constructs the script path relative to its own file. Changing the working directory will therefore leave the connection intact. A fake model supplies the query. The server interaction is real.

**Listing 2.2** · `reader.py`

```python
import asyncio
import sys
from pathlib import Path

from catalogue import KEY, Hit
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from pydantic import AnyUrl


class FakeModel:
    def term(self) -> str:
        return "checkpoint"


async def read(term: str) -> str:
    path = Path(__file__).with_name("catalogue.py")
    config = StdioServerParameters(
        command=sys.executable, args=[str(path)]
    )
    async with stdio_client(config) as streams:
        async with ClientSession(*streams) as session:
            await session.initialize()
            listing = await session.list_tools()
            if "find_note" not in {t.name for t in listing.tools}:
                raise RuntimeError("Missing tool")
            result = await session.call_tool(
                "find_note", {"query": term}
            )
            if result.isError:
                return "no usable result"
            hit = Hit.model_validate(result.structuredContent)
            if hit.uri != KEY:
                raise ValueError("Unexpected book")
            page = await session.read_resource(AnyUrl(KEY))
            body = getattr(page.contents[0], "text", "")
            if not hit.quote or hit.quote not in body:
                raise ValueError("Unverified quote")
            return f"{hit.quote} [{hit.uri}]"


async def main() -> None:
    async with asyncio.timeout(20):
        print(await read(FakeModel().term()))


if __name__ == "__main__":
    asyncio.run(main())
```

**Expected output**

```
A checkpoint records completed work. [book://notes/c7]
```

Follow the data after the tool returns. The result has a flag for tool errors. The client checks it before reading structured content. It then validates the returned object with its own copy of the contract. A server could be older, misconfigured or simply wrong. Validating at the receiving boundary makes failure easier to locate.

The client next checks the URI against the one it knows. An unexpected URI never reaches the resource reader. This avoids treating an arbitrary address as a request to access another source. In a multi-book service, use the caller's authorized catalogue and edition rules for this decision.

Finally, the client retrieves the text and looks for the exact quote. It also rejects empty quotes. An empty string is a substring of every Python string. Without the explicit guard, a broken server could pass this verification with no evidence at all.

The check runs against the same server that supplied the hit. It establishes consistency between the two responses. A compromised server could invent both. Stronger provenance might require a trusted ingestion record, a document fingerprint or verification against a separately stored source. Choose the check that matches the claim you intend to make.

### Step 4 · Follow the missing-note path

Consider a query for “oranges”. It passes the length rules. The server looks for the phrase and raises a value error. Under this SDK path the tool call produces an error result. The client returns “no usable result” without reading the chapter. The companion tests run that path through a second server process.

A deliberately vague message keeps the tiny demonstration short. For a production catalogue, design a typed outcome. A valid empty search can offer a spelling suggestion. A permission failure should avoid confirming a private book's existence. A server timeout should offer a bounded retry or a later attempt.

The current client checks one discovery page. That choice is justified by the single registered tool. Before generalizing the client, add cursor handling and enforce a maximum count. Also check negotiated features and verify that the selected tool still matches the contract you reviewed.

### Step 5 · Account for the cost of verification

Suppose a search takes 35 milliseconds and a remote resource read takes another 80. Reading one chapter after the search takes at least 115 milliseconds before local validation. Reading five chapters sequentially costs about 435 milliseconds under the same assumptions. The difference becomes audible in Chapter 8.

There are several ways to save time without losing the source. The server can offer a small passage resource with an immutable revision. The host can cache authorized content keyed by edition and reader. It can verify only the passages it plans to cite. Each option changes the evidence you retain or the work you repeat.

Assume three hits point into the same edition of one chapter. Group them by their reviewed source identity. One read can verify all three. If the version changes during the operation, discard the stale hits and start a fresh search once. Repeating indefinitely can keep a busy document in a permanent retry loop.

A cache entry needs an access policy even when the underlying chapter never changes. A student may lose access to a shared collection. Recheck permission before returning cached text. Expire or invalidate old entries when the policy changes. Sharing a model process does not imply sharing a reader's cached passages.

### Step 6 · Decide which claim the quote supports

The verified note contains five words if you count “A” as one. A reader asks, “What does a checkpoint record?” The answer “completed work” follows directly. A second reader asks, “Can I guarantee that a failed worker will resume without repeating any computation?” The same quote is relevant, but the guarantee does not follow from it.

Think about the gap in the second question. A checkpoint could record work only every ten pages. A crash after page nine might require all nine pages to run again. The quote remains accurate. Repeating work is still possible. This counterexample shows why a verified substring cannot establish a stronger guarantee about recovery.

A client can represent the distinction in its response policy. For a definition, display the short supported claim and the URI. For a guarantee, retrieve the section on checkpoint frequency and commit boundaries. If those passages are unavailable, state the narrower conclusion and identify the missing evidence. An honest limitation is useful teaching material.

Now suppose the reader asks, “Does this source explicitly mention SQLite?” The note contains no database name. The client can say that the displayed note does not mention SQLite. It cannot conclude that the entire book omits SQLite. The search scope determines the strongest negative statement you may make.

### Step 7 · Test a second representation

A client written by another team may render the text content blocks while your Python reader consumes structured content. Both clients can appear to work during a demonstration. A later release might change the structured URI while leaving an old address in a human-readable summary. A student would see different citations depending on the host.

A contract test should take one known result and compare the meaningful values across supported representations. It should also check how an empty result appears. If you support only structured clients, say so explicitly and provide a useful explanation to incompatible hosts. Silent substitution makes cross-client bugs hard to reproduce.

A similar decision applies to resources. A complete book may include images or several text sections. One client may understand only the first text item. Another may combine all parts. If an excerpt appears in a later part, our tiny reader would fail verification. Define a passage-sized resource for clients that need exactly one block. Alternatively, support the complete set of content types deliberately.

When a resource has multiple parts, preserve each part's address or position during comparison. Concatenating strings without a boundary can invent a phrase that never appeared in the source. Imagine one part ending with “check” and another beginning with “point”. Joining them silently produces “checkpoint”. A match across that artificial boundary may have no basis in the original document.

This is why the reader's first contract is so small. You can inspect every assumption. As more clients arrive, expand one assumption at a time and keep a fixture that would fail if you broke the old promise.

The final compatibility record should separate discovery, invocation, resource reading and citation rendering. For each stage record the observed result and any limitation. A host can pass invocation while offering no clickable resource view. That tells you where a user-interface improvement belongs.

Checked: 15 December 2026. See the [official SDK release documentation](https://pypi.org/project/mcp/1.29.0/), [local desktop connection guide](https://modelcontextprotocol.io/docs/develop/connect-local-servers) and [Pydantic model guide](https://docs.pydantic.dev/latest/concepts/models/). The supplied lock fixes the teaching environment.

## What goes wrong

### The process waits forever in a terminal

You launched the server instead of the client. It is waiting for input. Close that manual process and start the reader. The reader owns its child and sends the initialization request. Silence before a request is expected.

### The host lists a tool but fails on the first call

The client sends a field called `text` while the server expects `query`. Compare the discovered input schema with the submitted object. Repair the mapping and keep a contract test that uses the real session.

### The quote appears in the book yet verification fails

The search index normalized spacing or punctuation. Its excerpt differs from the original page. Preserve original spans during ingestion. Decide whether your display promises an exact quotation or a paraphrase. Label any paraphrase honestly.

### A convenient fallback leaks private material

An implementation retries a denied resource through a broader search account. The reader receives content outside their collection. Carry the original principal through both paths. A principal is the authenticated identity on whose behalf work runs. Stop when that identity lacks access.

## Interview corner

**Why expose both a tool and a resource?**

The tool answers a variable search request. The resource gives its result an independently readable location. A client can inspect the original context without submitting another search or model prompt.

**What does the SDK save you from implementing?**

It manages message parsing, dispatch, contract generation and session mechanics. You still design useful boundaries, decide permissions and validate the meaning of each result.

**How would you test compatibility with another host?**

Start with a public fixture and record initialization, discovery, a successful call and a controlled miss. Check resource and prompt support separately. Compare protocol results before comparing the wording of generated answers.

## Shelf step

Put a thin MCP adapter beside your existing Shelf service. Map a phrase to your current search operation. Return a short exact quote with a revision-aware URI. Resolve that URI through the same authorized reading path. Keep the v4 approval checks in charge of any state change.

Your first acceptance record should include the query, the tool identity, the returned source and the passage opened by the client. A second record should show that a missing or unauthorized source produces no quotation. Use public fixtures for any screenshots you share.

## Recap

- Begin with the evidence your reading screen must show.
- Register functions with the SDK and keep domain logic in your service.
- Use complete executable paths for desktop integration.
- Validate the result, source identity and quoted text independently.
- An exact quote can still support the wrong conclusion.

## Workbook pointer

Exercises: Workbook 7, Chapter 2.
