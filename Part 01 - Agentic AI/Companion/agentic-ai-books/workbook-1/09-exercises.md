# Workbook 1 · Chapter 9

## Web APIs with FastAPI

Copy `queue_api.py` and `test_queue.py` into a practice folder. Give every test a fresh store. These exercises have no supplied solutions.

### 1. Document the miss

Read the generated description of `GET /requests/{number}` and list its response codes. Compare them with what the route can really return. Add the missing 404 to the route decorator with a short description. Write one test for the published document and one for the real response. Explain why passing either test alone would not be enough.

### 2. A request called latest

Add `GET /requests/latest` below the existing `/requests/{number}` route. Predict the status and the error location. Run it, then move the route and try again. Decide what an empty queue should return. Test the empty case, a queue with two tickets and a normal number. Add a comment that would stop a teammate from moving the route back.

### 3. One press, two requests

Let a client send an `operation_id` with a new title. The same identifier with the same title must return the first ticket again. The same identifier with a different title must return 409. After each case, check how many tickets exist. Keep the lookup and the insert under one lock. Then explain why this protection disappears with two server processes, and what Chapter 10 offers instead.

### 4. The ticket that vanished

Add a delete route. Create tickets A, B and C, delete the first, then create D. Predict the number D receives and the contents of the queue. Run it and find what was lost. Repair the numbering so a number is never reused while the server runs. Choose the status for a successful delete and for deleting a missing ticket. Test both.

### 5. The store is down

Write a store whose `get` method raises your own `StoreDown` exception with a private detail in its message. Swap it in with a dependency override. Observe what the test client does before you add any handling. Then add an exception handler that returns 503 with a short safe message. Test that the private detail is absent. Confirm that a missing ticket still returns 404.

### 6. The second page repeats itself

List tickets with the newest first. Write one version that uses an offset and one that takes the last number the client saw. Create four tickets and read a page of two. Add a fifth ticket before reading the second page. Predict both second pages, then run them. Explain the repeated ticket. Say when a reader would prefer each version.

## Review

**Runs on your machine.** Start the app in two terminals on ports 8000 and 8001. Create a ticket on one and look for it on the other. Write down which promise in your API is broken and which layer has to fix it.
