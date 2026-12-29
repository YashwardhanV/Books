# Workbook 1 · Chapter 6

## Concurrency

Use short sleeps and fake clients. Compare rough durations, because exact timings vary between machines. These exercises have no supplied solutions.

### 1. Four programs, two durations

Write a coroutine that sleeps for 0.05 seconds. Run three of them in four ways. Await each call in turn. Build a list of three coroutine objects and await them in a loop. Create three tasks, then await those. Finally, use `gather` with a version that calls `time.sleep`. Predict which take about 0.05 seconds and which take about 0.15. Explain the one that surprised you.

### 2. Who keeps working after a failure?

Start three branches. A and C take 0.06 seconds. B fails after 0.02. Log when each one starts, finishes or is cancelled. Run them with default `gather`, then with a task group. After catching the failure, wait another 0.08 seconds before you print the log. Compare what happened to A and C. Choose one approach for a report that needs every title and one for a report that can show gaps.

### 3. A limit that limits nothing

In `branches.py`, move the creation of the semaphore inside `fetch`. Predict the list of paths and the peak before running it. One of the two printed lines still looks perfect. Write a test that fails for this version and passes for the original. Explain why checking only the titles would have missed the mistake.

### 4. When does the clock start?

Use one permit and three jobs that each take 0.05 seconds. Give each job a deadline of 0.08 seconds. First put the timeout outside the semaphore, so waiting counts. Then put it inside. Draw both schedules on paper and predict how many jobs succeed in each. Run both. Write the promise that each version makes to a reader.

### 5. A producer that has to wait

Create a queue with `asyncio.Queue(maxsize=3)`. Write one producer for twenty items and two consumers. Track the largest queue size you see. Prove that every item was handled exactly once. Stop the consumers cleanly at the end. Then remove the size limit and compare the largest size. Say what would happen with a million items and a slow consumer.

### 6. The work you stopped waiting for

Write a blocking function that sleeps for 0.2 seconds and then creates a file. Run it with `asyncio.to_thread` under a timeout of 0.05 seconds. Check for the file straight after the timeout, then again 0.3 seconds later. Predict both answers. Explain what the timeout stopped and what it did not. Suggest one way for a caller to learn whether the write happened.

## Review

Pick one exercise and draw its schedule again from memory. Mark where each task waited and who owned it. Note any task that could have been left without an owner.
