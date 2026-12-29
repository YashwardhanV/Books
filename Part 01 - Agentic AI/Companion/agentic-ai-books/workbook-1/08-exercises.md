# Workbook 1 · Chapter 8

## Working with data

Work out small answers by hand before you run any code. Use invented records. These exercises have no supplied solutions.

### 1. Move one average, not the other

Three readers finished 9 of 9 pages, 1 of 11 and 5 of 10. Calculate the page percentage and the average reader percentage by hand. Check both with NumPy. Now add a fourth reader. Choose their pages so the page percentage stays exactly the same while the reader average changes. Write one sentence for each number that a librarian could not misread.

### 2. The square that hid a mistake

You want to subtract each row’s own average from that row. Try `data - data.mean(axis=1)` on a two-by-two array with four different numbers. Check the answer by hand. Then try it on an array with three rows and two columns. Predict the shapes and the result. Read about the `keepdims` argument and repair the calculation. Keep the case that exposed the mistake as a test.

### 3. Small numbers that wrap around

Create an array holding 200 and 100 with the type `np.uint8`. Predict the result of adding the array to itself, then the result of its `sum` method. Run both and check the type of the sum. Explain what happened to 400. Then calculate the bytes needed for a million rows of 384 numbers in 32-bit and 64-bit floats. Confirm the rule with `nbytes` on a thousand rows.

### 4. Same best three, any block size

Give six passages these scores: p4 0.7, p1 0.9, p3 0.7, p6 0.2, p2 0.7, p5 0.9. Rank the best three, settling ties by identifier. Now process them in blocks of one, two, three and six, keeping three candidates per block, and merge. Every block size should agree. Then settle ties by arrival order inside each block but by identifier in the merge. Find the block size where the answer changes and explain why.

### 5. Missing, zero and “NA”

Write a CSV with readers 001 to 005. Book J has pages 8, an empty field and the text NA. Book P has 0 and 4. Try to read pages as integers and study the failure. Declare NA as missing and try again. Report rows, known values and the average for each book. Compare with a version that turns missing into zero. Add a rule that hides an average when fewer than half the values are known.

### 6. The join that invented pages

Reader 001 has sessions of 8 and 6 pages. Reader 002 has one session of 4. A second table lists clubs, and reader 001 belongs to two. Join the tables on the reader. Predict the number of rows and the page total before you look. Compare the total with the original sessions. Add a check that fails before the join when a key repeats. Then describe a question for which the longer table is the right one.

## Review

Choose one number you produced and write its full label. Include what a row means, how many values were known and what was left out. If the label feels too long, decide which part a reader could safely lose.
