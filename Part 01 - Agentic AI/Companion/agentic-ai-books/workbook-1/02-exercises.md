# Workbook 1 · Chapter 2

## The core language through Java eyes

Keep a clean copy of the chapter examples in `ch02`. Write your solutions in separate files. These exercises have no supplied solutions.

### 1. A preview of nothing

Write `preview(items, /, *, limit)` for a list of titles. A missing limit shows three titles. A limit of zero shows none. Write one test for a missing limit, one for zero and one for a limit longer than the list. Then replace your absence check with `limit or 3`. Record which test fails and why the other two stay green.

### 2. Where Java and Python divide

Predict the results of `-7 // 2`, `7 // -2` and `int(-7 / 2)`. Write down what Java’s integer division gives for the first two. Run them in Python. Look up the `%` operator and predict `-7 % 2` in both languages. Find one rule that connects `//` and `%` in Python, then check it with four pairs of numbers.

### 3. The index that kept its spelling

Build a topic index from “Trees”, “ graphs”, “TREES ”, “Lists” and “Graphs”. Treat titles as equal after trimming and case folding. Show the first spelling, trimmed, in order of first appearance. Test an empty list, a single title and a repeat after several other titles. Then write the version that searches the output list instead of a set. Predict its comparison count for 1,000 distinct titles and count them.

### 4. An empty reading log

Run the visits report with no rows and read the failure. Decide what a reader should see for an empty log and make the report show it. Then add the number of distinct chapters per book beside the visit count. For the original four rows, work out both Java numbers by hand before you run anything.

### 5. Two ways to put the best first

Take the rows from `ranking.py`. Sort by score using `reverse=True`. Then sort in ascending order and reverse the finished list with a slice. Predict both results before running them. Explain why B and A change places. State which version you would give a reader who expects ties to keep their arrival order.

### 6. Keys that collide

Start with the dictionary `{1: "Trees"}` and assign “Graphs” to the key `True`. Predict its length, the key it displays and the value. Next, try a tuple containing a list as a key. Explain both results using equality and hashing. Finally, write a small check that rejects a boolean chapter number before it reaches the dictionary.

## Review

Find one habit from Java that gave you a wrong prediction. Write the Python rule beside it. Keep the test from exercise 1. The same bug returns whenever zero or an empty value has a meaning.
