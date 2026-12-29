# 9 · Web APIs with FastAPI

## What you will build

A study group needs a shared queue of reading requests. A reader submits a title, receives an identifier and can look it up later. You’ll design the HTTP contract, validate incoming messages, swap the store in a test and inspect the generated API description. You’ll also see what breaks when a second server process starts with its own empty queue.

## Java bridge

> In Spring Boot, you might start with a controller and inject a service through its constructor. FastAPI can describe a route directly on a function. A dependency provider supplies the collaborator that function needs. Both approaches separate the HTTP conversation from the work behind it.

| Spring Boot       | FastAPI              | Role                    |
|:------------------|:---------------------|:------------------------|
| Rest​Controller    | FastAPI or APIRouter | Groups routes           |
| Get​Mapping        | app.get              | Selects GET             |
| Path​Variable      | Path                 | Identifies a resource   |
| Request​Param      | Query                | Modifies a request      |
| Request​Body       | Pydantic model       | Describes input         |
| Injected service  | Depends              | Supplies a collaborator |
| Response​Status    | status_code          | Declares success        |
| Exception handler | exception\_​handler   | Translates failures     |

The table uses short names. Java annotations and Python decorators participate in different mechanisms. A route decorator registers a callable with the application. FastAPI later inspects its signature to determine what it needs for each request.

## Concepts

### Start with one conversation

An **API** is an interface other programs can call. An HTTP API describes requests and responses using standard methods, addresses and status codes. The client could be a phone, a browser, a script or another server.

Imagine sending a reading request. The client chooses the POST method, the path `/requests` and a body containing a title. A successful server responds with status 201 and a representation of the new request. The response contains the identifier assigned by the server.

The client then uses GET on `/requests/1`. The path identifies one resource. To see the first ten requests in the collection, it uses `/requests?limit=10`. The part following the question mark supplies query parameters. A resource can have several representations and views without changing its identity.

A **header** carries metadata such as the content type. An HTTP body carries the submitted or returned content. A JSON client normally sets the content type to `application/json`. Test clients can set this header for you when you supply a JSON object.

A status code provides a compact outcome. A successful GET commonly returns 200. A successful creation can return 201. An absent item can return 404. A conflict with current state may justify 409. FastAPI normally returns 422 for input that fails its request validation.

An unexpected application failure generally belongs in the 500 family. A temporarily unavailable dependency can justify 503 if the application deliberately translates that condition. Returning a success status alongside an error-shaped body forces every client to rediscover an outcome HTTP could already express.

### Think about repeated requests

GET is intended to be safe. A client can retrieve a resource without asking the server to perform a business change. A server can still record operational information about the request. A route that deletes a record on GET violates the expectation a browser or cache may rely on.

An operation is **idempotent** when repeating the same request has the same intended effect as performing it once. Setting a particular resource to a specified representation can have that property. Appending a new item on every POST usually does not.

Imagine the server accepts a reading request and commits it, then the connection fails before the client receives its identifier. The client cannot infer from the timeout whether the operation happened. Sending the same POST again could create a second item. A user interface showing one button press can still trigger two writes.

One remedy is a client-supplied operation identifier stored with a uniqueness rule. If the same identifier returns with the same payload, the service can return the previous outcome. Reusing that identifier for a different payload should trigger a defined conflict. The database chapter explains why an in-memory check alone cannot settle simultaneous attempts.

### Separate the forms of a resource

A reader can choose a title. A reader should not choose the server’s next numeric identifier. The server may also keep internal fields such as a processing note. A public response does not need to expose those fields.

Separate input, internal and output shapes let you change one contract without silently changing the others. An input model can forbid extra keys. An output model can select exactly which fields appear in the response. The domain code can keep its own representation if the application needs it.

Pydantic helps FastAPI parse incoming data. A response model also describes the promised result and can filter extra data. If the server produces an invalid result, that is usually a server defect. The caller cannot repair the server’s response by changing an already valid request.

A model is only one layer of access control. A valid identifier says which resource a caller requested. It says nothing about whether the caller is entitled to see it. The examples in this chapter use local test data and have no user accounts. Keep the demonstration local.

### Where dependencies live

A dependency provider is a callable that FastAPI can invoke while preparing a request. It can receive parameters and declare dependencies of its own. The result becomes an argument to the route function. The provider might return a shared application service or construct a request-specific resource.

FastAPI typically reuses the result of the same dependency within a request. That does not imply the result must be the same across requests. A provider returning a module-level object chooses shared state. A provider constructing a new object on each request chooses separate state.

A database session usually belongs to one unit of work. A database engine and its connection pool usually live longer. A dependency using `yield` can surround use of the session with cleanup. Decide where a successful commit happens before sending a response that promises the write succeeded.

Testing becomes easier when the provider is explicit. You can replace the provider with an in-memory version or an unavailable dependency. The route and validation code remain the same. Clear the replacement afterward to avoid carrying one test’s choices into the next.

## Build it

**Checked: 14 December 2026** · Chapter folder `ch09`

### 1 · Look at a route without starting a server

The first program has one route. `Annotated` lets you attach metadata to a type. A checker sees an integer. FastAPI also sees the minimum and maximum values attached by the parameter helpers.

**page_api.py**

``` python
from typing import Annotated

from fastapi import FastAPI, Path, Query
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/books/{number}")
async def page(
    number: Annotated[int, Path(ge=1)],
    limit: Annotated[
        int, Query(ge=1, le=20)
    ] = 5,
) -> dict[str, int]:
    return {
        "book": number,
        "limit": limit,
    }


def main() -> None:
    with TestClient(app) as client:
        for url in [
            "/books/2",
            "/books/2?limit=8",
            "/books/0",
            "/books/2?limit=21",
        ]:
            reply = client.get(url)
            print(reply.status_code)
            if reply.is_success:
                print(reply.json())
            else:
                print(
                    reply.json()[
                        "detail"
                    ][0]["loc"]
                )


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
200
{'book': 2, 'limit': 5}
200
{'book': 2, 'limit': 8}
422
['path', 'number']
422
['query', 'limit']
```

The path contains a text representation of a number. FastAPI converts it to an integer and checks the lower bound. A query parameter arrives as text too. This is why strict input rules that make sense for a JSON body may be unsuitable for a URL.

The third request names a book but uses an unacceptable number. The fourth names a valid book number and asks for too many items. The error locations distinguish path from query. That information lets a client highlight the right control.

There is a difference between a path that fails to match and a matching path whose parameter fails validation. A missing segment can mean there is no route at that address. An existing parameterized route can match the segment and reject its contents afterward.

A test client runs the application in process. There is no public port, DNS lookup or deployment. This makes it a quick way to verify routing, validation and serialization. Network connectivity and reverse-proxy behaviour remain separate integration concerns.

### 2 · Create a queue with a deliberate lifetime

The next module holds the complete local application. The queue uses an ordinary lock because several synchronous handlers can run in separate worker threads. It stores frozen response objects and returns a fresh list for a collection request.

The example uses a concrete dependency type to keep the first version small. A later store can implement a protocol if several independent implementations need the same operations.

**queue_api.py**

``` python
from threading import Lock
from typing import Annotated

from fastapi import (
    Depends,
    FastAPI,
    HTTPException,
)
from fastapi import Path, Query
from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
)


class Create(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )
    title: str = Field(
        min_length=1, max_length=80
    )


class Ticket(BaseModel):
    model_config = ConfigDict(
        frozen=True
    )
    number: int
    title: str


class Store:
    def __init__(self) -> None:
        self.items: dict[
            int, Ticket
        ] = {}
        self.lock = Lock()

    def add(self, title: str) -> Ticket:
        with self.lock:
            number = len(self.items) + 1
            ticket = Ticket(
                number=number,
                title=title,
            )
            self.items[number] = ticket
            return ticket

    def get(
        self, number: int
    ) -> Ticket | None:
        with self.lock:
            return self.items.get(number)

    def first(
        self, limit: int
    ) -> list[Ticket]:
        with self.lock:
            return list(
                self.items.values()
            )[:limit]


app = FastAPI(title="Reading queue")
memory = Store()


def store() -> Store:
    return memory


Source = Annotated[Store, Depends(store)]


@app.post("/requests", status_code=201)
def submit(
    body: Create, source: Source
) -> Ticket:
    return source.add(body.title)


@app.get("/requests/{number}")
def detail(
    number: Annotated[int, Path(ge=1)],
    source: Source,
) -> Ticket:
    ticket = source.get(number)
    if ticket is None:
        raise HTTPException(
            404, "Request missing"
        )
    return ticket


@app.get("/requests")
def listing(
    source: Source,
    limit: Annotated[
        int, Query(ge=1, le=50)
    ] = 10,
) -> list[Ticket]:
    return source.first(limit)


if __name__ == "__main__":
    print(app.title)
```

**Expected output**

``` text
Reading queue
```

The module prints only its title when executed as a script. A server imports the module and looks up the `app` object. The main guard keeps the two uses separate. The decorators execute during import because registering routes is part of constructing this application.

The provider returns the same store for each request inside this process. If it returned `Store()` each time, the POST would add a ticket to one store and a later GET would look in another. The lifetime decision is as important as the method signatures.

The lock protects the read of the current length and the insertion as one critical section. A **critical section** is work that competing threads must not interleave in a way that breaks a shared rule. The store has no deletion operation, so the next length-based number remains unused in this limited design.

If you added deletion, removing the first of three tickets would leave keys two and three. The next length-based identifier would be three again. The lock could faithfully protect an incorrect calculation. A persistent service should let a suitable database mechanism allocate identifiers.

The collection route copies the available values before slicing. That is acceptable for a tiny demonstration. A service with millions of rows should request only the required rows from the storage layer. Chapter 10 will make the ordering requirement visible in SQL.

### 3 · Follow a ticket through the interface

Keep the application beside the next script. The demonstration uses a new store so earlier activity cannot determine the first identifier. The override maps the original provider function to a replacement callable.

**conversation.py**

``` python
from fastapi.testclient import TestClient

from queue_api import Store, app, store


def main() -> None:
    empty = Store()
    app.dependency_overrides[store] = (
        lambda: empty
    )
    try:
        with TestClient(app) as client:
            created = client.post(
                "/requests",
                json={
                    "title": "  Graphs "
                },
            )
            print(
                created.status_code,
                created.json(),
            )
            found = client.get(
                "/requests/1"
            )
            print(
                found.status_code,
                found.json(),
            )
            missing = client.get(
                "/requests/8"
            )
            print(
                missing.status_code,
                missing.json(),
            )
            bad = client.post(
                "/requests",
                json={"title": " "},
            )
            print(bad.status_code)
            print(
                client.get(
                    "/requests"
                ).json()
            )
    finally:
        app.dependency_overrides.pop(
            store
        )


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
201 {'number': 1, 'title': 'Graphs'}
200 {'number': 1, 'title': 'Graphs'}
404 {'detail': 'Request missing'}
422
[{'number': 1, 'title': 'Graphs'}]
```

The final list contains one ticket. The invalid request never reached the store. A good integration test checks the lasting result of a failure, along with its status code. An endpoint that writes before discovering a problem can otherwise appear to reject an operation it actually performed.

The override key must be the same callable used by `Depends`. Creating a new function with the same spelling gives you another object. Chapter 1’s distinction between names and objects determines whether the replacement takes effect.

The application object stores the override mapping. The `finally` block removes this demonstration’s replacement. When tests run concurrently against one shared app, competing overrides can still interfere. A factory that constructs a fresh application for each test is another useful design.

### 4 · Check the interface as a client would

These tests keep the route separate from its in-memory implementation. A client submits data and later reads the collection. Every test receives a new store.

**uv run pytest -q test_queue.py**

``` python
from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient

from queue_api import Store, app, store


@pytest.fixture
def client() -> Iterator[TestClient]:
    fresh = Store()
    app.dependency_overrides[store] = (
        lambda: fresh
    )
    try:
        with TestClient(app) as local:
            yield local
    finally:
        app.dependency_overrides.pop(
            store
        )


def test_create(
    client: TestClient,
) -> None:
    result = client.post(
        "/requests",
        json={"title": " SQL "},
    )
    assert result.status_code == 201
    expected = {
        "number": 1,
        "title": "SQL",
    }
    assert result.json() == expected
    assert (
        client.get("/requests/1").json()
        == expected
    )


def test_reject(
    client: TestClient,
) -> None:
    result = client.post(
        "/requests",
        json={"title": "X", "number": 7},
    )
    assert result.status_code == 422
    assert (
        client.get("/requests").json()
        == []
    )


def test_missing(
    client: TestClient,
) -> None:
    assert (
        client.get(
            "/requests/1"
        ).status_code
        == 404
    )


def test_limit(
    client: TestClient,
) -> None:
    for name in ["A", "B"]:
        client.post(
            "/requests",
            json={"title": name},
        )
    result = client.get(
        "/requests?limit=1"
    )
    assert result.json() == [
        {"number": 1, "title": "A"}
    ]
```

**Expected output**

``` text
4 passed
```

The rejection test includes a valid title. If it used a blank title as well, the 422 response could come from the wrong constraint. A test intended to protect server-assigned identifiers should fail when you remove only the unknown-field rule.

The limit test checks order along with size. Returning either one of the two tickets would satisfy a length assertion. A reader asking for the first ticket expects a particular item. Once a database replaces the dictionary, an explicit ordering clause becomes essential.

### 5 · Read the contract your clients see

**OpenAPI** describes paths, operations, parameters, request bodies and responses in a machine-readable document. FastAPI constructs one from route declarations and model information. The next program retrieves the document through the same interface a client would use.

**description.py**

``` python
from fastapi.testclient import TestClient

from queue_api import app


def main() -> None:
    with TestClient(app) as client:
        spec = client.get(
            "/openapi.json"
        ).json()
    routes = spec["paths"]
    print(sorted(routes))
    create = routes["/requests"]["post"]
    print(sorted(create["responses"]))
    print(
        create["requestBody"]["required"]
    )
    models = spec["components"][
        "schemas"
    ]
    print(models["Create"]["required"])
    print(models["Ticket"]["required"])


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
['/requests', '/requests/{number}']
['201', '422']
True
['title']
['number', 'title']
```

The generated request and response shapes make the identifier policy visible. The input requires only the title. The response includes both the number and the title. The automatic validation response appears alongside the declared creation status.

An exception raised inside a function may describe a real outcome that the generated document cannot infer. For example, the detail route can raise 404. To document it explicitly, add a `responses` description for that status to the route decorator. The documentation declaration and the runtime behaviour need separate checks.

A contract review should compare the published description with sample interactions. If a client depends on an error body, define its shape and test that shape. Human readers can use the interactive documentation to explore a route. Automated consumers need stable names, field meanings and response codes.

### 6 · Run locally and choose the correct kind of handler

**Runs on your machine.** From the chapter folder, run `uv run uvicorn queue_api:app --host 127.0.0.1 --port 8000`. The text before the colon is the module. The text after it names the application object. Uvicorn is a server that can run an ASGI application. ASGI is the interface between this server and an asynchronous Python web application.

Expect a startup message indicating a listener on the local address. Open `http://127.0.0.1:8000/docs` in your browser. Submit a title through POST, then retrieve the returned number through GET. Stop the local server with Ctrl+C. Restarting it creates a new process and clears the demonstration queue.

The first route in this chapter used `async def` for a tiny calculation. The queue routes use ordinary `def` because their store can wait on a thread lock. FastAPI normally dispatches synchronous route functions to a thread pool. An asynchronous route runs on the event loop and can await compatible clients there.

The framework cannot automatically offload every ordinary helper you call inside an asynchronous route. If an asynchronous handler calls a blocking database driver directly, the event loop can still stall. Choose an asynchronous driver for awaited work or keep the blocking operation in an appropriate worker thread.

The lock in this example protects only threads sharing the same store. Two server processes each create their own dictionary and lock. One process could create ticket one while another returns 404 for it. A shared database gives both processes a common source of state and a way to coordinate writes.

### A design check · Can a page change between requests?

The queue currently returns a prefix. A larger catalogue needs a way to continue. An offset of twenty means the database should skip twenty rows in the chosen order. If a new title arrives before the first page, the old twentieth item can move onto the second page. A reader may see it twice.

A continuation based on the last observed ordering key avoids some shifts. If you sort by creation time, several items can share the same timestamp. Include a unique identifier after the time to settle ties. Return enough information for the next request to resume after that exact pair.

A continuation still cannot promise an unchanging snapshot when the underlying records change. If readers require a stable export, identify the version being exported or construct a suitable snapshot. A browsing interface can often tolerate recent changes. Give the two use cases different guarantees when their needs differ.

Keep the continuation separate from a claim of permission. A reader who presents an identifier must still be allowed to see the underlying resource. A service can validate the token’s format and still need a separate access decision.

The page size also affects the database. An endpoint that accepts an unlimited number of records can consume memory long before the first response byte leaves the server. A bounded query parameter and a corresponding storage limit should agree. Retrieving every row and slicing afterward protects only the response size.

## What goes wrong

### A route mistakes a word for an identifier

**Clue.** A path ending in `latest` returns an integer validation error. **Cause.** A parameterized route matched the word before a fixed route had a chance. **Repair.** Register specific routes before overlapping general routes or give them unambiguous paths.

### A valid POST disappears immediately

**Clue.** Creation returns 201 but the next GET fails. **Cause.** The provider created a fresh store on each call, or the second request reached another worker. **Repair.** Trace the resource lifetime and use shared persistent storage for a multi-process service.

### A schema exposes a field the client should never set

**Clue.** The creation form asks for an internal identifier. **Cause.** A storage or response model was reused for input. **Repair.** Define a separate creation shape and reject unexpected fields when the interface requires it.

### The test sees a real dependency

**Clue.** A fake store remains empty even though the request succeeded. **Cause.** The override key points to a different function object. **Repair.** Import the exact provider registered with the dependency declaration and clean up the override after the test.

## Interview corner

### 1 · What determines where a parameter comes from?

A name matching a path placeholder comes from the path. Simple extra parameters commonly come from the query. A Pydantic input model usually comes from the body. Explicit metadata can refine the declaration.

### 2 · Why keep the store outside the route?

The route translates an HTTP conversation. A separate store owns persistence decisions and can be replaced in tests. That separation makes lifetime and failure policies easier to examine.

### 3 · Is an async endpoint always faster?

Its advantage depends on useful waiting that can overlap. Blocking calls inside it can delay unrelated requests. Measure the actual dependency and choose a compatible execution model.

## Shelf step

Write the public contract for listing books, listing chapters inside a book and retrieving one section. Specify how a client distinguishes a missing parent from an existing parent with no children. Give each collection a stable order and a bounded page size.

Treat importing a book as a separate operation. Define the input shape, a success response containing stored counts and an error response locating invalid Markdown. Keep storage details outside the public response. Chapter 10 gives the service somewhere durable to put the result.

## Recap

- Use paths for resource identity and query parameters for view choices.
- Separate writable fields from server-assigned and private fields.
- Give each dependency the lifetime its state requires.
- Test the public contract and lasting effects of rejected requests.
- Compare generated documentation with real success and failure responses.

## Workbook pointer

Exercises: Workbook 1, Chapter 9.
