# Workbook 1 · Chapter 3

## Objects and types

Keep `identifiers.py`, `lookup.py` and `rendering.py` beside your work so you can import them. These exercises have no supplied solutions.

### 1. Both fields or neither

Add a chapter number to the `Chapter` class. It must be one or greater. Then add a method that changes the title and number together. If either new value is invalid, both old values must survive. Test a bad title with a good number, then a good title with a bad number. Check the stored values after each failure, as well as the exception.

### 2. Equal today, different tomorrow

Create two entries with the same key and title. Compare them. Append a note to one and compare them again. Predict both answers first. Then try to put an entry into a set and read the error. Explain why `Key` works there and `Entry` does not. Write a function that keeps the first entry for each key without hashing any entry.

### 3. A catalogue that remembers questions

Write a class that satisfies `Catalogue` without importing it. It must record every key it receives. Pass it to `display` and check the recorded keys. Now change its parameter type to `str` and run mypy in strict mode. Copy the important line of the error. Restore the parameter, then change the result type to plain `str`. Predict whether mypy accepts that version and explain why.

### 4. Swap the parents

Define a class that inherits from `Numbered` first and `Marked` second. Predict its output and the first four names in its resolution order. Next, replace `super().render()` inside `Numbered` with `Text.render(self)`. Predict the output for both parent orders. One of them loses something. Then get the same formatting with two ordinary functions and compare how easy each version is to follow.

### 5. Do not lose the type

Write a generic function that returns the second item of a sequence, or `None` when there is no second item. Test a list of keys, a tuple of titles and a list with one item. Use `assert_type` to record what the checker should infer. Then change the return type to `object | None` and run mypy. Note what the caller can no longer do with the result.

### 6. A bookmark that tells the truth

Design a frozen `Bookmark` with a book code, a revision, a chapter number and a character offset. Write a function that compares it with the current book and returns one of three named outcomes. The place is available, the source changed or the book is missing. Work through a title edit, a new chapter inserted earlier and a deleted book. Say which cases your fields cannot detect.

## Review

Choose one mistake that mypy caught and one that only a test caught. Write a sentence on why each tool missed the other mistake.
