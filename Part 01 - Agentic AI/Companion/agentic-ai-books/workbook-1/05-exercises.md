# Workbook 1 · Chapter 5

## Pydantic and data contracts

Keep `packet.py`, `interval.py` and `configuration.py` beside your work. Use invented data only. These exercises have no supplied solutions.

### 1. Six spellings of a page

Make one model with a strict integer page and one with a tolerant integer page. Send each the JSON values `true`, `1`, `"1"`, `1.0`, `1.5` and `null`. Write a table of twelve predictions before you run them. Record the accepted value or the error type. Pick the policy you would use for a JSON body and the one you would use for a setting. Give a reason for each.

### 2. Missing, null and blank

Extend `Edit` with an optional title. Write a function that applies an edit to a stored title and subtitle. Test an empty object, a null subtitle, a new subtitle and a blank subtitle. Only one of the four should be rejected. Decide what a null title means and enforce it. Then switch the dump to `exclude_none=True` and record which request now does the wrong thing.

### 3. A patch that breaks the pair

Store a span from page 5 to page 9. A client changes only the end, to page 3. Apply the change with `model_copy(update=...)` and print the result and its length. Explain what did not run. Then write an update function that checks the combined values. Confirm that a rejected patch leaves the stored span as it was.

### 4. Errors a reader can use

Turn validation errors into short messages such as “Part 2 has a blank title”. Handle the three error types from `explain.py` and add a fallback for the rest. Then submit a title longer than 80 characters that contains the word SECRET. Check whether SECRET appears in the raw error list. Write a test that proves it never appears in your messages.

### 5. Rename a field without a bad day

Version two of the packet calls the page `start_page`. For a while, old clients will still send `page`. Accept either name. Reject a message that sends both with different values. Decide what to do when both agree and write the decision down. Test all four messages. Then compare the `required` list in the old and new schemas and say which client a change there would break.

### 6. Which setting won?

Use a temporary `.env` file with a batch of 12. Predict the value with only the file, then with an environment variable of 8, then with 5 passed to the constructor. Next, set the environment variable to 500. Predict whether the program falls back to the valid 12 or fails. Try an empty string too. Explain why failing at startup helps the person who runs the service.

## Review

Take one rule from this chapter that a model can check and one that only the database can settle. Write the message a client should receive for each.
