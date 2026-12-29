# 2 · The core language through Java eyes

## What you will build

A reader saves a bookmark at position zero. The next morning, your program opens the last page instead. You’ll fix that bug, turn a short reading log into a useful report and design a function that keeps separate readers’ histories apart. The same language rules will help you read unfamiliar Python without translating every line into Java.

## Java bridge

> In Java, a method expecting a boolean will refuse an integer. Python asks an object how it behaves in a condition. An empty collection and zero both answer “false.” That makes some loops delightfully short. It also means a missing bookmark and a perfectly good bookmark can take the same branch.
>
> Think of `==` as the usual place to ask a question you might express with `equals` or `Objects.equals`. Python’s `is` asks whether two names point to the very same object. Java’s reference comparison with `==` is closer to this second question.

## Concepts

### Three different questions about a bookmark

A bookmark can be absent. It can point at the first character. It can point somewhere later. A developer writes `saved or last`, hoping to choose a reasonable fallback. The expression silently merges the first two cases.

To see why, begin with the values. An `int` holds a whole number. Python integers grow as needed, subject to available memory. You can calculate a large count without picking between Java’s `int` and `long`. You still need to respect the range of any database column that will store that count.

A `float` generally holds a binary floating-point approximation. Many decimal fractions have no exact finite representation in binary. A progress fraction like one third already needs a rounding policy when displayed. Keep the underlying counts where possible. You can always format them to one decimal place later.

Division has two common spellings. With integer inputs, `/` gives a floating-point result and `//` gives the floor of the quotient. The floor is the greatest integer at or below the result. Negative three divided by two therefore floors to negative two. Java’s integer division truncates toward zero, producing negative one here. This difference shows up in offsets measured relative to a starting position.

A `str` represents Unicode text. It is an immutable sequence of code points. A user may see several code points as a single character. Even an accented letter can have more than one internal spelling. A position in decoded Python text need not be a byte position in a file. Save which unit you use alongside any long-lived bookmark.

A `bool` has two values, `True` and `False`. Capitalization matters. Comparisons produce these values. Ordinary conditions can also examine the **truth value** of other objects. Zero, an empty string, an empty list and `None` all count as false. The string `"0"` counts as true. It contains one character.

`None` is Python’s single object for the absence of a value. A parameter annotated `int | None` can receive an integer or that object. The vertical bar means a union of possible types. It says nothing about whether the caller can omit the argument. Omitting an argument requires a default value.

When you write `left or right`, Python returns the left operand if it counts as true. Otherwise it evaluates and returns the right operand. The result can be an integer, a string or any other object. The matching `and` expression stops at a false left operand. This early stopping is called short-circuit evaluation.

A good condition starts with a precise question. “Is there a saved position?” needs `saved is not None`. “Has the reader moved beyond the beginning?” needs a positive position. “Is this list empty?” often needs only `if not items`. Decide the question before choosing the shorter spelling.

### Choose a collection by the promise it makes

Think about four requirements for a reading log. Every visit matters. Each book needs a count. You want to know whether a reader has visited a book before. You also want a compact identifier for one chapter.

A **list** preserves order and permits repeated values. It plays the role of an `ArrayList`. Appending a title at the end is a natural representation of another visit. Looking for a particular title can require scanning the entire list.

A **dictionary**, written `dict`, associates keys with values. A Java `HashMap` gives you a similar lookup operation. Python dictionaries also preserve insertion order. Updating an existing key leaves its position alone. In a report, this lets you keep the order of first appearance while changing the counts.

A **set** records distinct elements. Think `HashSet`. Membership usually takes constant time on average with suitable keys. Iteration order carries no presentation promise. Sort a set before turning it into a report whose order matters.

A **tuple** fixes a sequence of references after creation. The pair `("java", 3)` can identify a chapter. A Java record also groups values, but gives its components names. A tuple’s meaning depends on the reader knowing the order. Once that becomes hard to remember, give the fields names in a data class.

Dictionary keys and set members must be **hashable**. A hash is a number used to narrow the search for a matching value. Equal keys must have equal hashes, and a key’s hash must remain stable during its life. A tuple of a string and an integer works. A tuple containing a list fails because the list is unhashable.

A small trap follows from Python’s numeric equality. `True` compares equal to `1`. A dictionary can treat them as the same key. If a service receives a boolean where it expects a chapter number, a later lookup may quietly succeed. Chapter 5 catches that problem at the point where data enters.

### Read from the outside in

The slice `visits[1:4]` selects positions one, two and three. The left edge is included. The right edge is excluded. This convention makes adjacent slices fit together. The first three visits end where the remaining visits start.

A negative position counts from the end. Position negative one means the last item. An omitted start or stop uses the relevant end for the direction of travel. A third number gives the step. The expression `visits[::-1]` walks backwards through the entire sequence.

A list slice makes a new outer list. It can be expensive if you take the first million elements just to count them. A single index outside the valid range raises `IndexError`. A slice reaching past the end simply stops. That difference can either simplify a preview or hide a missing page.

**Unpacking** gives each element of a sequence its own name. In `book, chapter = key`, Python expects exactly two values. A starred target can collect the rest into a list. This turns a positional data format into local names the next line can explain.

A **comprehension** builds a collection from an expression and one or more loops. Read the loop first. Then check any condition. Finally read the expression at the front to learn what goes into the result. Expand it into an ordinary loop when you need separate error handling or several side effects.

## Build it

**Checked: 14 December 2026** · Chapter folder `ch02`

### 1 · Rescue position zero

The expression between `return` and the end of the line chooses a result with an inline condition. Python evaluates the condition first and evaluates only the selected branch.

**bookmark.py**

``` python
def resume(
    saved: int | None, last: int
) -> int:
    return (
        last if saved is None else saved
    )


def main() -> None:
    positions: list[int | None] = [
        None,
        0,
        8,
    ]
    for saved in positions:
        print(
            saved,
            saved or 90,
            resume(saved, 90),
        )
    print(bool("0"), bool(0))
    print(-3 // 2, -3 / 2)


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
None 90 90
0 90 0
8 8 8
True False
-2 -1.5
```

The first column shows what arrived. The next two columns show the old and corrected choices. Only the middle row distinguishes the two implementations. A test suite containing one missing bookmark and one positive bookmark could pass both versions.

The annotation gives a checker an extra clue. In the branch where `saved is None` is false, a checker can narrow the remaining type to `int`. Narrowing means ruling out possibilities using evidence from the current path. This is one reason to express the condition directly.

### 2 · Make a report without losing order

Each row contains a book code and a chapter number. The input includes a repeat because the reader came back to the same material. Decide which parts of the report should count that visit twice.

**visits.py**

``` python
def main() -> None:
    rows = [
        ("java", 3),
        ("python", 1),
        ("java", 3),
        ("java", 4),
    ]
    first, *later = rows
    print(first, len(later))
    print(rows[-2:])
    print(len(set(rows)))

    counts: dict[str, int] = {}
    for book, chapter in rows:
        counts[book] = (
            counts.get(book, 0) + 1
        )

    for book, total in counts.items():
        share = total / len(rows)
        print(
            f"{book}: {total} ({share:.1%})"
        )

    seen = [
        n for b, n in rows if b == "java"
    ]
    print(seen)
    print(sorted(set(seen)))


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
('java', 3) 3
[('java', 3), ('java', 4)]
3
java: 3 (75.0%)
python: 1 (25.0%)
[3, 3, 4]
[3, 4]
```

The dictionary starts empty. On the first Java visit, `get` returns the supplied default of zero. The assignment installs one. Later visits find the existing count. You never need a separate pass to discover which books exist.

The method `items` supplies key and value together, ready to unpack. The f-string formats the fraction with `.1%`. Python scales it for percentage display and shows one decimal place. The stored fraction is unchanged. Formatting early would replace a usable number with text.

Notice a small safety property. Empty input would break the first unpacking operation. The percentage loop itself would run zero times. If this were a real report, decide what the heading should say for an empty log before unpacking the first item. A helpful message belongs closer to the reader than an unpacking error.

The final two lines answer different questions. The first records the chapter numbers in reading order. The second lists the chapters touched at least once in numeric order. A set helped with the latter. Using it earlier would destroy evidence about repeat visits.

### 3 · Build a function callers can read

A teammate proposes `summary("Java", 3, 8, True)`. The boolean could mean include drafts, reverse order or show percentages. The function signature can make the decision visible.

A parameter after `*` or a starred positional parameter is **keyword-only**. The caller must name it. A parameter written `*pages` receives extra positional arguments as a tuple. A parameter written `**tags` receives extra named arguments as a dictionary. Its annotation describes each captured value.

**summary.py**

``` python
def summary(
    book: str,
    *pages: int,
    newest_first: bool = False,
    **tags: str,
) -> str:
    order = list(pages)
    if newest_first:
        order.reverse()
    owner = tags.get("reader", "guest")
    return f"{owner} | {book} | {order}"


def main() -> None:
    pages = [5, 2, 9]
    options = {"reader": "Mira"}
    print(summary("Java", *pages))
    print(
        summary(
            "Java",
            *pages,
            newest_first=True,
            **options,
        )
    )
    print(pages)


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
guest | Java | [5, 2, 9]
Mira | Java | [9, 2, 5]
[5, 2, 9]
```

The star gathers values in the definition and spreads them at the call site. The double star spreads dictionary entries into named arguments. Passing the same argument twice by different routes raises `TypeError`. Python makes the conflict visible instead of silently choosing a winner.

The function makes an editable list from the tuple. Calling `reverse` mutates that list and returns `None`. The original pages stay in reading order. Notice that “newest” here means last recorded. Sorting by page number would give the wrong answer if the reader went back.

There is a design cost to accepting arbitrary tags. A misspelling like `raeder` falls through to the guest name. If reader identity is required, declare a named parameter. Keep flexible keyword capture for genuine extension points, such as a wrapper forwarding options to another function.

### 4 · Give each caller a fresh history

Default argument expressions run when Python executes a definition. A default list can therefore outlive the call that first edited it. You can observe the lifetime directly in a tiny program.

**history_demo.py**

``` python
def shared(
    name: str, history: list[str] = []
) -> list[str]:
    history.append(name)
    return history


def record(
    name: str,
    history: list[str] | None = None,
) -> list[str]:
    if history is None:
        history = []
    history.append(name)
    return history


def main() -> None:
    print(shared("Ana"))
    print(shared("Dev"))
    print(record("Ana"))
    print(record("Dev"))
    chosen: list[str] = []
    record("Mira", chosen)
    print(chosen)


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
['Ana']
['Ana', 'Dev']
['Ana']
['Dev']
['Mira']
```

The first function is a deliberate reproduction of the bug. The second moves allocation into the call. It still respects a caller who supplies an empty list. Replacing the check with `history = history or []` would lose that property. This is the bookmark bug again, now wearing a different type.

A second design could return a new list every time. That would keep callers from seeing edits through existing references. Both behaviours can be reasonable. Choose one, document it and test the observable consequence.

### 5 · Sort by a rule

A **lambda** is a small unnamed function whose body consists of an expression. The `key` argument to `sorted` takes a function that computes the value used for ordering. Python’s sort is stable. Equal keys keep their input order.

**ranking.py**

``` python
def main() -> None:
    rows = [("B", 4), ("A", 4), ("C", 7)]
    by_score = sorted(
        rows, key=lambda row: -row[1]
    )
    by_both = sorted(
        rows,
        key=lambda row: (
            -row[1],
            row[0],
        ),
    )
    print(by_score)
    print(by_both)
    print(rows)


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
[('C', 7), ('B', 4), ('A', 4)]
[('C', 7), ('A', 4), ('B', 4)]
[('B', 4), ('A', 4), ('C', 7)]
```

Negating the score places a larger score earlier in an ascending sort. The tuple compares its first components before using the second to break ties. The first report lets arrival order settle a tie. The second uses the title. Decide which behaviour readers should be able to rely on before you publish a ranking.

### A code review · Three versions of a reading index

Imagine receiving a pull request for a report listing the first time each topic appeared. The sample sequence is “Trees,” “Graphs,” “Trees,” “Lists,” “Graphs.” The expected result is “Trees,” “Graphs,” “Lists.” The reviewer has a small problem. The developer’s output contains the right three words in a different order.

The first version converted the list to a set. It solved the uniqueness requirement. The report also needs the order of first appearance, which a set never promised to preserve. Sorting the result would produce a predictable alphabetic order. It would still fail the example.

A second version starts with an empty output list. For every title, it checks whether the title already appears in that list. When the title is new, it appends it. The result is correct. For five items the difference in runtime would be hard to notice.

Now consider ten thousand distinct titles. The first membership test inspects no previous titles. The second may inspect one. The last may inspect 9,999. Adding those counts gives 49,995,000 candidate comparisons in the simple worst-case trace. You can have a correct algorithm that ages poorly as the collection grows.

A third version keeps a set of seen titles alongside the output list. Membership checks consult the set. New values enter both collections. The list remembers order and the set supports lookup. This approach trades extra memory for fewer comparisons on average.

For hashable values, `list(dict.fromkeys(titles))` offers another concise version. Building the dictionary keeps the insertion position of the first occurrence. Iterating over the dictionary yields its keys. Wrapping that iteration in `list` materializes them in order. The expression works because of two separate dictionary promises.

Which version would you keep? For exact string matches with a short explanation, the dictionary expression can be enough. If the product wants to show the original title while ignoring case during comparison, the explicit loop gives you two places to store different representations.

Suppose the first title is “Trees” and the next is “TREES.” One requirement may treat them as a single subject while keeping the first spelling for display. A comparison key built with `casefold` supports case-insensitive text comparison more broadly than simple lowercasing. The display list can retain the original text.

Case folding also needs a product decision. A code reference about identifiers might deliberately distinguish `List` from `list`. A rule appropriate for a human topic index could corrupt a programming glossary. Keep the original source text available when normalizing values for search.

There is another wrinkle. Some titles contain spaces at their ends. Trimming before comparison would merge those labels. Removing every internal space would merge titles that readers may consider different. State each transformation in the order you apply it. A diagnostic report can then explain why two entries were combined.

The final review should mention the empty input, a single title, repeated adjacent titles and a repeat after several unrelated entries. Those four cases tell you more about the rule than a long list of unique titles. They also expose accidental dependence on sorting.

This reasoning will matter later in AI applications. A retrieval system may return several overlapping passages about the same topic. Removing duplicates can change which evidence reaches the model. Preserving the first result can preserve a ranking, while sorting a set can destroy it. The small collection choice you made here can change a later answer.

### Reading a signature at a glance

Read `def pick(items: list[str], /, *, limit: int = 3) -> list[str]` as a compact agreement. Parameters before the slash are positional-only. Here the caller supplies the collection positionally. The star forces the limit to be named. The default allows a call with only the collection.

A positional-only parameter lets the function author change an internal parameter name without breaking callers that used it as a keyword. A keyword-only option makes the call explain what a bare number means. Most small functions need neither marker. Add one when it communicates a real constraint, and keep names meaningful even when callers never type them.

The same parameter rules apply to default values and keyword calls together. In a report, a limit of zero can deliberately request an empty preview. A missing limit might request the application default. A keyword-only `limit: int | None = None` communicates both the optional call syntax and the two allowed kinds of value. The implementation still has to respect zero.

## What goes wrong

### One book disappears during an update

**Clue.** Two input rows become one dictionary entry. **Cause.** The key contains only the book title, so later chapters overwrite earlier ones. **Repair.** Key by book and chapter together, or make the value a list if repeated rows matter.

### An equality test depends on where you ran it

**Clue.** Identical titles sometimes fail a comparison using `is`. **Cause.** Python may reuse some objects. Equal content alone gives no identity guarantee. **Repair.** Compare text with `==`. Keep identity tests for a shared sentinel such as `None`.

### A heading loses letters

**Clue.** Removing a prefix with `strip("Chapter ")` also removes letters from the other end. **Cause.** The argument names a set of characters to trim. **Repair.** Use `removeprefix("Chapter ")` for a literal prefix and trim whitespace separately.

### A list becomes empty in the caller’s view

**Clue.** The function returned a populated history but the caller’s empty list stayed empty. **Cause.** A false-value fallback created a replacement. **Repair.** Test explicitly for absence. Add a regression test using an existing empty list.

## Interview corner

### 1 · Why can a tuple fail as a dictionary key?

A tuple fixes the references it contains. Hashing it still requires hashing every component. One list inside the tuple makes the tuple unhashable.

### 2 · When is a comprehension the wrong tool?

Use a loop when you need a distinct response to each failure, several state changes or an early exit. A comprehension works best when the result collection is the main point.

### 3 · What makes a keyword-only parameter useful?

It makes an important choice visible at each call. It also allows later options to join a signature without changing the meaning of older positional calls.

## Shelf step

Define the order of sections within a chapter. A stable book code, chapter number and section position can distinguish headings that share a title. Decide whether positions start at zero or one. Keep that convention visible at the interface.

A heading can appear twice in a chapter. A list can preserve both occurrences in source order. A dictionary keyed only by heading text would silently discard one. Keep a separate lookup index if fast access becomes necessary.

## Recap

- Ask explicitly about absence when zero or emptiness carries meaning.
- Choose collections by their rules for identity, order and repetition.
- A slice excludes its right endpoint with a positive step.
- Named options make important choices visible at the call site.
- Allocate fresh mutable defaults inside the function.

## Workbook pointer

Exercises: Workbook 1, Chapter 2.
