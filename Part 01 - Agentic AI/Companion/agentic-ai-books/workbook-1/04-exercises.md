# Workbook 1 · Chapter 4

## Idiomatic Python

Keep `counts.py` and `trace_calls.py` beside your work. Use temporary folders for any files you create. These exercises have no supplied solutions.

### 1. Every bad line in one report

The chapter reader stops at the first bad line. Write a second producer that yields a value or a failure record for every line. Use the lines “12”, “x”, “-3” and “7”. The report must show two accepted counts and name lines 2 and 3. Then generate ten thousand bad lines. Keep an exact failure count while storing only the first ten examples.

### 2. The file owns its grammar

Predict what `counts` does with `+7`, `1_000`, `007`, a digit with spaces around it, the Arabic-Indic digit `٣` and the superscript `²`. Run all six. Then write a parser that accepts only the ASCII digits 0 to 9, after trimming spaces. Try `str.isdigit` as your check and find an input it accepts wrongly. Keep all six cases as a parameterized or looped test.

### 3. The generator that outlived its file

Write a function that opens a file in a `with` block and returns `counts(source)` from inside it. Predict which line fails: the call to your function or the first `next`. Read the exception type closely. The parser also handles that type, so explain why it did not become a `BadCount`. Repair the function in two ways. For each, name who closes the file and when.

### 4. Write your own context manager

Write a class with `__enter__` and `__exit__` that prints when a named section opens and closes. Use it in three functions. One finishes normally, one returns early and one raises an error. Predict the printed lines for each. Then make `__exit__` return `True` and run the failing case again. Describe what the caller can no longer see. Restore the honest version.

### 5. Success before the work begins

Apply the chapter’s `trace` decorator to `counts`. Create the generator, print “created”, then consume it. Predict where “end counts” appears. Explain why this trace would report success for a file with a bad final line. Move the tracing so “end” appears only after the last line is read. Check that a failure partway through is not reported as a success.

### 6. Runs, totals and lost groups

Use the days A, A, B, A. Produce the consecutive runs with `groupby` and the overall totals with a dictionary. Then sort the days before grouping and compare. Next, save the result of `list(groupby(days))` and read the groups afterwards. Predict what is left in them. Fix the code so the saved groups keep their items.

## Review

For each exercise that used a generator, write down when the work really happened. Mark any place where your first answer was “when I called the function”.
