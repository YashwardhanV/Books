# Workbook 1 · Chapter 10

## Databases from Python

Exercises 1 to 4 use SQLite and need no server. Exercises 5 and 6 are marked “Runs on your machine” and need the practice PostgreSQL database from the chapter. Never point them at a database with real work in it. These exercises have no supplied solutions.

### 1. The replacement that lost the original

Copy `replace_packet.py`. Move the delete into its own transaction, before the inserts. Predict what the program prints. Notice that the expected error still appears. Write a test that passes for the original program and fails for this one. Read the titles through a new session. Explain why a test that checks only for the exception accepts both versions.

### 2. Four rows at the door

Using `Entry`, try to save a position of zero, a missing position and a position already used in the same packet. Then save the same position in a different packet. Predict which rule answers each attempt. Next, make a small table with only a check that the position is positive, and allow nulls. Try zero and then a missing position. Explain the difference using SQL’s third truth state.

### 3. Seen, sent and saved

Create an SQLite database file in a temporary folder. Add an entry in one session. Read the titles from a second session before the flush, after the flush and after a rollback. Then add the entry again, commit and read once more. Predict all four lists. Repeat with the in-memory address from the chapter. One answer changes. Find out what the two in-memory sessions share, and say which setup makes the better test.

### 4. Pages with matching titles

Store the titles A, B, B, B and C. Page through them two at a time, ordered by title. For the first version, continue after the last title only. Predict which rows never appear. For the second, order by title and identifier and continue after the exact pair. Test that every row appears exactly once. Add a test for an empty first page.

### 5. Both checks said yes

**Runs on your machine.** Make a practice table where the pair of packet and position is unique. Open two Psycopg connections. Ask both whether position 1 in packet A exists, before either one writes. Insert and commit from the first. Then insert from the second. Predict which exception appears. Roll back, read the stored title and return a message suited to the losing caller. Explain why asking first did not help.

### 6. A new rule for old rows

**Runs on your machine.** Finish the chapter’s migrations and insert two reviews. Write revision `a003`, which adds a required integer column called `priority` without a default. Predict what the upgrade does. After it fails, check the current revision and the columns. Repair the revision so old rows get a sensible value. Then mark one review as done, downgrade to `a001` and upgrade again. Record what came back and what did not.

## Review

Choose the exercise whose first prediction was furthest from the result. Write the promise it makes to a reader and the test that protects that promise. Then work through Gate A at the end of Chapter 10 in your own Shelf project before starting Part 2.
