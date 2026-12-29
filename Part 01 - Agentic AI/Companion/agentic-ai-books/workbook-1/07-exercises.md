# Workbook 1 · Chapter 7

## Testing and code quality

Work on a copy of the Chapter 7 files. Start from ten passing tests in `test_titles.py` and `test_catalogue.py`. These exercises have no supplied solutions.

### 1. Break it on purpose

Make four separate changes to `catalogue.py`, restoring the file after each one. Remove `raise_for_status`. Return an empty string for a 404. Collapse repeated spaces inside a title. Check the status before testing for 404. For each change, predict which test will fail and with what kind of failure. Run the suite and correct your predictions. Note any test that failed for a reason you did not expect.

### 2. Replies nobody planned for

Add four replies to the fake server: a 204 with no body, a 200 with an HTML page, a 429 and a 302. Predict what `find` does with each. Record the real outcome. Then decide what a caller should learn from each one. Change `find` only where the current result would mislead them, and write the test before the change.

### 3. The test that passes for the wrong reason

Write a small in-memory store that rejects blank titles and duplicate identifiers. Test the duplicate rule with a second item that also has a blank title. Delete the duplicate rule and watch the test stay green. Repair the test so only the duplicate rule can satisfy it. Check the stored items as well as the error. Delete the rule again to prove the repaired test works.

### 4. Two tests that need each other

Create a fixture with session scope that returns an empty dictionary. Write one test that adds an item and one that expects an empty dictionary. Run them in both orders by naming the tests on the command line. Predict which order fails. Repair the problem without changing either test’s body. Describe one resource where a wider scope would still be a good choice.

### 5. A log line with nothing to hide

Add a duration field to the JSON event. Then log an event with an extra field called `notes` that contains private text. Write a test that checks the exact set of keys in the output. Next, pass the private text as the event name itself and look at the line. Your key test still passes. Add a rule that stops this second leak, and test it.

### 6. Covered but unprotected

Write one test that calls `normalize` and `find` for all five fake books, ignores every exception and asserts nothing. Measure branch coverage for `catalogue.py`. Then repeat the four changes from exercise 1 against this test alone. Compare its coverage with the number of defects it finds. Write two sentences you could use in a code review about a coverage target.

## Review

Set up the pre-commit hook from the chapter in a practice repository. Commit a type error and confirm the hook stops it. Then write down one mistake from this chapter that the hook would let through.
