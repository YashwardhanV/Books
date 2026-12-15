# Workbook 1 · Chapter 1

## The Python mental model

Use a separate practice folder. Keep a clean copy of the chapter examples. These exercises have no supplied solutions.

### 1. The double print

In a fresh interpreter, import the draft twice and call its formatter twice with two different titles. Predict the exact visible lines before running anything. Compare that run with two separate processes that each import the draft once. Explain what survives between calls and what survives between processes.

### 2. A quiet command

Write a module that returns a reading reminder for a supplied topic. Running the file must print a single example. Importing the module must produce no text. Record a command that proves each condition. Add a test that would catch an accidental startup print.

### 3. The disappearing snapshot

Create two names for the same list of headings. Append through one name, then rebind it to an empty list. Draw the names and lists after each operation. Change one line so the second name keeps the original contents. Repeat with a list containing a list. Explain the difference.

### 4. A substitute writer

Create a test double that records every topic it receives. Pass it into the supplied preview function. Verify that the client receives the original topic exactly once and that the returned slip has no trailing spaces. Use a second topic to rule out a hard-coded title.

### 5. The notebook that only works on Tuesday

Copy the notebook. Define a new variable in a cell, read it in a later cell, then delete the defining cell. Save the document. Compare what happens when you run the last cell immediately and after restarting the kernel. Repair the notebook so a clean run succeeds.

### 6. Explain a failure

Describe the difference between an unclosed quote in the final line of a module and an unknown name inside a function that nobody has called. Predict whether an earlier top-level print can appear in each case. Test the predictions in throwaway files.

## Review

Keep one prediction you got wrong. Write down what you observed and the rule that now explains it. Keep Shelf in its own project.

