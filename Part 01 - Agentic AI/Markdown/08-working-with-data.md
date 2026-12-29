# 8 · Working with data

## What you will build

A report says readers finished 80% of the assigned pages. The same data gives another analyst 50%. Both calculations are correct, yet they answer different questions. You’ll reconstruct the disagreement, inspect missing observations and write a repeatable report using NumPy and Polars. You’ll also calculate a small similarity ranking by hand and in code, preparing for the vectors that appear later in the series.

## Java bridge

> A Java `double[][]` is an array of references to arrays. Its rows can have different lengths. A regular two-dimensional NumPy array has a rectangular shape and a common element type. A single operation can apply to an entire column.
>
> A Polars data frame resembles a typed table. A column expression can play the role of a SQL expression. The lazy API lets you describe a query before requesting execution. Java stream pipelines offer a familiar way to think about that separation.

## Concepts

### Name the unit of observation

Start with two assignments. One reader finished all nine pages of a short packet. Another finished one page of a longer packet containing eleven pages. Together they read ten out of twenty pages. A uniformly chosen assigned page has a completion fraction of one half.

Now choose a reader uniformly. The first reader completed 100% of their assignment. The second completed roughly 9.09%. Their average completion fraction is about 54.55%. These two averages disagree because the second calculation gives each reader equal weight.

Weighting matters only when the individual rates differ. With twelve of fifteen pages and four of five, both readers have completed 80%. Both ways of averaging would then agree.

Consider instead a reader who finished eight out of eight pages and another who finished zero out of two. The combined page fraction is eight tenths. The mean of their individual fractions is one half. You can now reproduce the opening disagreement with ten pages and two rows.

A **unit of observation** describes what one row represents. A row per reader, per assignment or per reading session gives different weights to active readers. A reader with twelve sessions appears twelve times in a session table. Averaging across those rows gives that reader twelve votes.

Before loading a file, write the question in words. “How much of the assigned material was read?” suggests summing completed and assigned pages separately. “How far did the typical reader get?” needs a rule for combining assignments per reader and a choice of summary statistic.

### Shape and type carry meaning

A NumPy array has a **shape**, a tuple giving the length of each axis. An array with two rows and three columns has shape `(2, 3)`. A single sequence of three numbers has shape `(3,)`. That trailing comma marks a one-element tuple.

An **axis** is a direction in the array. Summing over axis zero collapses the row dimension, leaving one sum per column. Summing over axis one collapses the column dimension, leaving one sum per row. Ask which dimension should disappear before choosing an axis number.

The **dtype** describes how each element is represented. A fixed-width integer array has different overflow behaviour from an ordinary Python integer. A 32-bit floating-point number uses four bytes for its value. A million rows of 384 such values require 1,536,000,000 bytes for the raw elements alone.

That estimate excludes additional arrays, indexes and the Python process. Creating a second full matrix for a temporary calculation can double the largest part of your memory use. Later, calculating every pair of similarities can be far more expensive than storing the original vectors.

**Vectorization** expresses a calculation over arrays so compiled routines can handle many elements without a Python loop around every number. A vectorized expression can still allocate large intermediate results. Predict output shape and memory before celebrating the shorter code.

### Broadcasting is a shape rule

Suppose every row contains two measurements. You want to subtract the average of each column from every row. A matrix of shape `(3, 2)` and a vector of shape `(2,)` can participate in one subtraction. NumPy matches dimensions from the right. Dimensions are compatible when they are equal or one of them is one. Missing leading dimensions behave like ones for this comparison.

This rule is called **broadcasting**. It allows a smaller operand to participate without first building a repeated copy of it. The result still needs space. A column of shape `(3, 1)` plus a row of shape `(1, 4)` produces twelve values with shape `(3, 4)`.

Trouble begins when the dimensions happen to match for the wrong reason. A square matrix can accept a vector along the wrong axis without any shape error. A small rectangular example with different row and column counts makes an excellent test.

### Files answer different questions

CSV stores rows as text separated by delimiters. It is easy to inspect and exchange. Its type information often comes from the reader’s inference rules. A code like `0012` can lose its leading zeros when interpreted as a number. Text containing a comma needs appropriate quoting.

JSON can describe nested records, lists and explicit nulls. A file containing one JSON array differs from a stream containing one JSON object per line. Choose the corresponding reader. A stream of newline-delimited objects can be convenient when a producer writes one event at a time.

Parquet is a binary column-oriented format that stores schema information. Analytical readers can often load just the columns needed by a query. Compression and metadata may reduce work further. The format is useful for repeated analysis where manual text editing is unnecessary.

A **null** represents a missing value in a table. A floating-point NaN is a special numeric value representing an undefined or unavailable numerical result. They have different handling in many systems. A recorded zero is another possibility entirely. A reader who completed zero pages supplied information.

## Build it

**Checked: 14 December 2026** · Chapter folder `ch08`

### 1 · Reproduce both percentages

Each row represents one reader with one assignment. Column zero contains completed pages. Column one contains assigned pages. The explicit integer type keeps the counts separate from the later ratios.

**completion.py**

``` python
import numpy as np


def main() -> None:
    rows = np.array(
        [[8, 8], [0, 2]], dtype=np.int64
    )
    print(rows.shape, rows.dtype)
    print(rows.sum(axis=0).tolist())
    done = rows[:, 0]
    assigned = rows[:, 1]
    if np.any(assigned <= 0):
        raise ValueError(
            "invalid denominator"
        )
    per_reader = done / assigned
    print(per_reader.tolist())
    print(
        f"readers {per_reader.mean():.0%}"
    )
    print(
        f"pages {done.sum() / assigned.sum():.0%}"
    )


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
(2, 2) int64
[8, 10]
[1.0, 0.0]
readers 50%
pages 80%
```

The colon in `rows[:, 0]` selects every row. The second index selects one column. Both resulting arrays have shape `(2,)`, so division pairs corresponding elements. The result contains floating-point numbers even though the inputs contain integers.

The check before division rejects zero-length assignments. One product might instead exclude those readers and report how many were excluded. Another might define an empty assignment as complete. The correct choice belongs to the report’s contract. Quietly replacing every zero with one changes the question without telling the reader.

A production report must also handle a table with no rows. On empty inputs, a universal-looking condition can be misleading. No entry violates a positive-count requirement when there are no entries to check. Verify that the population exists before presenting a percentage.

### 2 · Observe a view and a copy

NumPy basic slices often return a **view**, an object that refers to the original data buffer. That differs from a Python list slice, which creates another outer list. A selection using an array of indices generally produces a copy.

**views.py**

``` python
import numpy as np


def main() -> None:
    data = np.array(
        [[2, 4], [6, 8], [10, 12]]
    )
    means = data.mean(axis=0)
    print(means.tolist())
    print((data - means).tolist())
    column = data[:, 0]
    saved = column.copy()
    column[0] = 99
    print(data[0].tolist())
    print(saved.tolist())
    print(np.shares_memory(column, data))
    print(np.shares_memory(saved, data))


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
[6.0, 8.0]
[[-4.0, -4.0], [0.0, 0.0], [4.0, 4.0]]
[99, 4]
[2, 6, 10]
True
False
```

The column averages are six and eight. Subtracting them centers each column around zero. The subtraction here creates a result without altering the integer input. The later assignment through `column` does modify that input. The independent copy preserves the original first column.

A small view can also keep a large underlying buffer alive. If you retain one row from each large file, the original arrays may remain reachable through those row views. Copying a few selected rows can reduce long-lived memory even though copying costs more at the moment of selection.

The right question is ownership again. During a short calculation a view can be ideal. At a boundary where a caller expects an independent snapshot, a copy can express the intended lifetime.

### 3 · Rank three study topics

A **vector** is an ordered sequence of numbers. Give each topic two hand-written features. The first counts examples about trees and the second counts examples about graphs. A query interested only in trees has vector `[1, 0]`.

The dot product multiplies matching coordinates and adds the products. With this query, it simply selects the first coordinate. A long chapter with many examples can win by size alone. **Cosine similarity** divides the dot product by the product of the vector lengths. It compares direction while ignoring a common positive scaling of either vector.

**similarity.py**

``` python
import numpy as np


def main() -> None:
    titles = ["Mixed", "Trees", "Graphs"]
    docs = np.array(
        [[3, 4], [2, 0], [0, 5]],
        dtype=np.float64,
    )
    query = np.array([1.0, 0.0])
    lengths = np.linalg.norm(
        docs, axis=1
    )
    q_length = np.linalg.norm(query)
    if q_length == 0 or np.any(
        lengths == 0
    ):
        raise ValueError("zero vector")
    raw = docs @ query
    score = raw / (lengths * q_length)
    print(raw.tolist())
    print(score.tolist())
    for i in np.argsort(
        -score, kind="stable"
    ):
        print(
            titles[i], f"{score[i]:.2f}"
        )


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
[3.0, 2.0, 0.0]
[0.6, 1.0, 0.0]
Trees 1.00
Mixed 0.60
Graphs 0.00
```

The mixed chapter has length five because three squared plus four squared equals twenty-five. Its dot product with the query is three, giving a cosine of 0.6. The shorter trees chapter points exactly along the query direction and scores one.

The `@` operation combines a three-by-two matrix with a length-two vector. It produces one number per row. Compare this with `docs * query`, which multiplies corresponding elements through broadcasting and leaves a three-by-two array. The shape reveals whether you reduced the coordinates.

A zero vector has no direction. Dividing by its length cannot yield a meaningful cosine. The example rejects the batch. A search application might omit zero vectors and record how many were skipped. Whichever policy you choose, use it consistently during indexing and querying.

An **embedding** is a numerical representation learned from data. Its coordinates need not correspond to features you can name. The arithmetic above still applies when the representation and similarity measure have been chosen appropriately. A high score measures a relationship in that representation. It cannot establish that a passage answers a question correctly.

### 4 · Preserve identifiers across formats

This example creates a CSV, reads it with a declared schema, then writes equivalent JSON and Parquet files. The temporary directory is cleaned up after the comparisons.

**formats.py**

``` python
from pathlib import Path
from tempfile import TemporaryDirectory

import polars as pl


def main() -> None:
    with TemporaryDirectory() as folder:
        root = Path(folder)
        csv = root / "log.csv"
        csv.write_text(
            "reader,book,pages\n"
            "001,Java,8\n"
            "002,Python,0\n"
            "003,Java,\n",
            encoding="utf-8",
        )
        frame = pl.read_csv(
            csv,
            schema_overrides={
                "reader": pl.String,
                "pages": pl.Int64,
            },
        )
        print(frame["reader"].to_list())
        print(frame["pages"].to_list())
        js = root / "log.json"
        pq = root / "log.parquet"
        frame.write_json(js)
        frame.write_parquet(pq)
        print(
            pl.read_json(js).equals(
                frame
            )
        )
        print(
            pl.read_parquet(pq).equals(
                frame
            )
        )


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
['001', '002', '003']
[8, 0, None]
True
True
```

An identifier often consists entirely of digits while having no arithmetic meaning. The explicit string type keeps the leading zeros. The empty page field becomes null. The zero remains an observed zero.

The equality checks establish a round trip for this particular data. They cannot prove every future JSON file will retain every width, date or decimal type. JSON has fewer native distinctions than a typed analytical table. When exact types matter, compare the returned schema as well as the values and document the conversion.

A reader can now ask why the third record is missing. Was the assignment skipped, or did an upload fail? The table alone cannot tell you. Preserve the missing marker until the product supplies a defensible rule.

### 5 · Make the denominator visible

A Polars expression describes work on a column. You can combine expressions inside a grouping operation to calculate several measures from the same rows. The output below shows the number of records beside the number of observed values.

**observed.py**

``` python
import polars as pl


def main() -> None:
    data = pl.DataFrame(
        {
            "book": ["J", "P", "J", "P"],
            "pages": [8, 0, None, 4],
        }
    )
    report = (
        data.lazy()
        .group_by("book")
        .agg(
            pl.len().alias("rows"),
            pl.col("pages")
            .count()
            .alias("known"),
            pl.col("pages")
            .mean()
            .alias("average"),
        )
        .sort("book")
        .collect()
    )
    for row in report.iter_rows():
        print(row)


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
('J', 2, 1, 8.0)
('P', 2, 2, 2.0)
```

The J group contains two rows and one observed page value. Its reported mean is eight. Replacing the missing value with zero would turn that mean into four. The P group includes a real zero and a four, giving a mean of two. Dropping zero along with null would double its reported mean.

The expression `pl.len()` counts rows in the group. Counting a column counts its non-null values. The aliases give the output fields names chosen for the report. Explicit sorting makes the printed order predictable regardless of how grouping is executed.

The call to `lazy` creates a query plan. Operations describe the result until `collect` asks Polars to execute the plan. For a file-backed workload, starting with `scan_parquet` can let the optimizer move a filter or selection closer to the file reader. Calling `read_parquet` first has already loaded data before the lazy plan begins.

The final iteration converts a small summary into printable Python rows. Iterating over millions of input rows in Python would give up much of the benefit of column operations. Keep bulk transformations inside the query and cross into ordinary Python for a bounded result.

### 6 · Turn an exploration into a reproducible notebook

Start Jupyter from this chapter’s directory with `uv run --with jupyter jupyter lab`. Create a Python notebook using the project environment. The following complete cell checks a report’s assumptions before displaying any conclusion. It can also run as a script named `audit_data.py`.

**audit_data.py**

``` python
import polars as pl


def main() -> None:
    rows = pl.DataFrame(
        {
            "reader": [
                "001",
                "002",
                "002",
            ],
            "done": [8, 0, 0],
            "assigned": [8, 2, 2],
        }
    )
    duplicates = (
        rows.group_by("reader")
        .len()
        .filter(pl.col("len") > 1)
    )
    bad = rows.filter(
        (pl.col("done") < 0)
        | (
            pl.col("done")
            > pl.col("assigned")
        )
        | (pl.col("assigned") <= 0)
    )
    print("rows", rows.height)
    print(
        "repeated readers",
        duplicates.height,
    )
    print("invalid counts", bad.height)


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
rows 3
repeated readers 1
invalid counts 0
```

The repeated reader changes the combined denominator from ten to twelve. A report that treats both duplicated rows as real assignments would show eight twelfths instead of eight tenths. Every individual count still passes the range checks.

A duplicate reader could also be legitimate if a reader has two assignments. The audit assumes one assignment per reader for this particular sample. For repeated assignments, use an assignment identifier or an appropriate composite key. Deleting repeated rows blindly can erase real events.

The parentheses around Polars conditions matter. Each comparison builds an expression. The vertical bar combines those expressions element by element. Python’s ordinary `or` would ask for the truth of an entire expression at once. Array and table libraries often reject that ambiguous request.

For actual exploration, start by recording the file identity, row count, schema, missing counts and key assumptions. Keep a small table showing exactly which records violate each rule. Restart the kernel and run the notebook from the top before sharing a figure or conclusion.

Move transformations that will run repeatedly into a module. Let the notebook call those functions and explain what changed. A small test with the eight-page and two-page assignments protects both denominator policies long after the notebook is closed.

### A memory budget for the first retrieval experiment

Suppose you collect ten thousand passage vectors, each with 384 coordinates stored as four-byte floats. The matrix needs 15,360,000 bytes for the coordinates. One query of the same dimension needs 1,536 bytes. A dense vector of ten thousand scores requires another 40,000 bytes at that precision.

A direct matrix-vector product fits this question nicely. It yields one score per passage. A matrix comparing every passage with every other passage produces a hundred million scores instead. At four bytes per score, that result alone requires 400,000,000 bytes. The answer to a different question can cost much more than the source data.

For larger collections you can process passages in blocks. Compute the best few candidates from each block and merge those candidates under one consistent ranking rule. Suppose you need the best five overall. A passage outside its own block’s best five already has five competitors ahead of it. It cannot enter the global best five under that same total order.

Ties make the words “same total order” important. Choose a stable identifier as a final comparison key. Use the same direction for that key during the local selection and the final merge. Otherwise different block sizes can choose different passages from an equal-score group.

The simple argument also assumes you can select each candidate independently. A later rule limiting the number of results from one book changes the problem. Five higher-scoring passages from the same book might all compete for a single allowed place. A discarded sixth passage from another book could become relevant.

This is why a retrieval report should describe both the scoring rule and the selection rule. A demonstration of correct cosine arithmetic cannot establish that your final list covers the right evidence. Test small invented examples where you can name the desired result before running the ranking.

Finally, store the original passage identifier beside each row. An integer offset into an array is a temporary address. Rebuilding the array with a new ordering can change that address. A citation needs a route back to the source that survives ordinary storage changes.

The coordinates themselves also need a version. Two models can produce vectors with identical dimensions and unrelated meanings. A shape check would accept the multiplication, yet the ranking could be useless. Record which representation produced the stored vectors and make the query follow the same convention. When that convention changes, treat rebuilding the stored representations as part of the migration.

## What goes wrong

### An average changes after a join

**Clue.** The row count increases even though no new reading sessions occurred. **Cause.** A lookup table has multiple records for one key. **Repair.** Check key uniqueness before the join and compare counts afterward. Decide deliberately whether repeated matches should multiply rows.

### A report drops the leading zeros

**Clue.** Reader 001 appears as 1. **Cause.** Type inference treated an identifier as a number. **Repair.** Declare its text type while reading the original file. Converting back to text after the loss cannot recover an unknown original width.

### A normalization step gives the wrong direction

**Clue.** Scores look plausible on a square sample but fail on a rectangular one. **Cause.** A reduction used the wrong axis or a vector broadcast across columns. **Repair.** Record the expected shape after each operation and test one hand-calculated row.

### Memory stays high after selecting a single row

**Clue.** Keeping a small sample retains a much larger allocation. **Cause.** A view refers to the original array. **Repair.** Inspect shared memory and copy the small result when it needs a longer independent lifetime.

## Interview corner

### 1 · Why might two correct averages disagree?

They assign different weights. The ratio of total pages weights larger assignments more heavily. The mean of individual completion rates gives equal weight to each observed reader under the one-row-per-reader rule.

### 2 · When can broadcasting be expensive?

It can describe a large result using tiny inputs. Combining a million-by-one column and a one-by-million row can request a trillion output elements.

### 3 · Why retain both a row count and a non-null count?

Together they reveal how many observations support a statistic. A mean of eight based on one observation deserves different scrutiny from the same mean based on a thousand.

## Shelf step

Plan an import audit with one row per source section. Keep the stable identifier, source position, character count and whether the section contains readable text. Check for duplicate positions and missing identifiers before reporting a successful import.

For a future retrieval experiment, keep row order linked to stable identifiers. A vector at position seventeen means little if a later sort changes which passage occupies that position. Carry the mapping through every transformation.

## Recap

- State what a row represents before choosing an average.
- Track array shapes, axes and numeric types through each operation.
- Distinguish shared views from independent copies.
- Preserve missing values separately from observed zeroes.
- Keep reusable transformations in code and use notebooks to explain evidence.

## Workbook pointer

Exercises: Workbook 1, Chapter 8.
