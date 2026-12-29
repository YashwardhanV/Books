# 3 · Objects and types

## What you will build

A catalogue shows two copies of a chapter after an editor corrects its title. You’ll separate a chapter’s identity from the words used to display it. Then you’ll build a small search function that accepts an ordinary catalogue or a test double. By the end, you can explain which mistakes the type checker catches and which ones still require a test.

## Java bridge

> Start with three Java tools you already know. A record groups named values. An interface names operations a consumer can call. An abstract base class can share an implementation and require subclasses to fill in gaps.
>
> Python offers a data class, a protocol and an abstract base class for those jobs. The interesting difference lies in how a class qualifies. A writer can satisfy a protocol without importing it. A type checker compares the operations the writer offers with the operations the consumer requires.

## Concepts

### Decide what counts as the same thing

An editor changes “Trees” to “Binary trees.” Should your application create a new chapter? Most readers expect their bookmark to survive that edit. Their bookmark points to a particular part of a book. The title helps them recognize it.

Consider the opposite situation. Two volumes each contain a chapter called “Introduction.” Matching the titles would merge unrelated material. The application needs a rule for identity that survives a change in wording.

A **value object** represents something whose meaning comes from its contents. Two coordinates describing the same location can be interchangeable. An **entity** represents something you track across changes. A chapter can remain the same entity through several edits. Its stable identifier can itself be a value object.

Python’s object identity answers a smaller question. It tells you whether two references reach the exact same in-memory object. Two database reads can produce different Python objects representing the same row. A reliable design distinguishes that fact from the question a reader cares about.

### Follow an instance through construction

A class is an object that describes how its instances behave. Calling the class usually creates an instance and initializes it. The method `__new__` handles creation. Most application classes inherit that machinery unchanged. The method you normally write is `__init__`. It receives the new instance and establishes its initial state.

The first parameter of an ordinary instance method is conventionally named `self`. Java makes the receiver available as `this`. Python includes the receiver in the parameter list. When you call `chapter.rename("Graphs")`, Python supplies the instance for you.

Retrieving `chapter.rename` gives you a **bound method**. It remembers which instance to use. You can pass it to another function and call it later. That is the same freedom you used with the heading writer in Chapter 1. The method carries one extra piece of information, its receiver.

A class body executes when Python creates the class. A list assigned in that body can be shared by every instance that reads it through the class. Assigning `self.notes = []` during initialization creates a fresh list for each instance. The location of the assignment determines the lifetime.

### Keep an invariant true

An **invariant** is a condition that must remain true after every supported operation. A chapter title must contain at least one visible character. That rule should apply when the chapter first arrives and when somebody renames it.

A property lets a caller use attribute syntax while a method computes or checks the value. You can expose `chapter.title` and centralize its validation in one setter. A failed update should leave the previous title intact. Validate the candidate first and assign only after it passes.

A leading underscore, as in `_title`, signals internal use by convention. It does not prevent another module from writing directly to the attribute. A property gives cooperating callers a clear route. Treating it as a security boundary would be a mistake.

Special methods have names surrounded by double underscores. They let familiar operations ask objects to participate. The built-in `str` uses `__str__` for a readable description. The built-in `repr` seeks a developer-facing representation through `__repr__`. Equality uses `__eq__`. Implement these methods when you can state a clear meaning for the operation.

### Read the type from the consumer’s chair

Suppose a search page needs one operation. Given a chapter key, it asks for a title and accepts the possibility of a miss. A database client can do that. A dictionary wrapped in a small class can do it too. Neither needs to know how the page renders its result.

A **protocol** expresses a structural requirement. The checker looks for compatible members, including their parameter and result types. A class can satisfy it by coincidence. An explicitly inherited abstract base class expresses a family relationship and can supply shared methods. Python’s `abc` module provides the machinery.

A **generic** lets you state a relationship between types. Imagine a helper that returns the first item of a sequence. For a sequence of chapter keys, the result should be a chapter key. For a sequence of titles, it should be a string. A type parameter carries that information from the input to the output.

Using `object` for the result would lose that relationship. Using `Any` would let many operations proceed without checking. A type parameter keeps the useful part of the caller’s knowledge. The helper can stay general while its caller receives a precise answer.

## Build it

**Checked: 14 December 2026** · Chapter folder `ch03`

### 1 · Give a title one route into the object

This example raises `ValueError` when text has the right type but an unacceptable value. The `try` block attempts an edit. Its matching `except` block handles the failure. Chapter 4 follows failures across several functions.

**chapter.py**

``` python
class Chapter:
    def __init__(
        self, title: str
    ) -> None:
        self.title = title

    @property
    def title(self) -> str:
        return self._title

    @title.setter
    def title(self, raw: str) -> None:
        cleaned = raw.strip()
        if not cleaned:
            raise ValueError(
                "blank title"
            )
        self._title = cleaned

    def __str__(self) -> str:
        return f"Chapter: {self.title}"


def main() -> None:
    item = Chapter("  Trees ")
    print(item)
    item.title = "Binary trees"
    try:
        item.title = "   "
    except ValueError as exc:
        print(exc)
    print(item)


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
Chapter: Trees
blank title
Chapter: Binary trees
```

The constructor uses the public spelling `self.title`. That assignment reaches the setter, even during initialization. Each later assignment takes the same route. The setter writes to `_title` because writing to `title` would call itself again.

Read the final output as evidence about timing. The rejected update did not erase “Binary trees.” An alternative implementation might assign the stripped text first and then check it. That version would report the same error while leaving the object in a broken state. A test that checks only the exception would miss the difference.

A property works well when an operation feels like reading or assigning a local field. Hiding a network request inside a property makes its cost hard to see. A method named `fetch_title` tells callers to expect work and possible failure.

### 2 · Give the key value semantics

A **data class** uses annotated fields to generate ordinary methods. By default these include initialization, a representation and equality. The `frozen` option blocks ordinary field reassignment. The `slots` option restricts the usual instance storage to declared slots for this simple class.

**identifiers.py**

``` python
from dataclasses import dataclass, field
from enum import Enum


class State(Enum):
    DRAFT = "draft"
    READY = "ready"


@dataclass(frozen=True, slots=True)
class Key:
    book: str
    number: int

    def __post_init__(self) -> None:
        if self.number < 1:
            raise ValueError(
                "positive chapter only"
            )


@dataclass
class Entry:
    key: Key
    title: str
    state: State = State.DRAFT
    notes: list[str] = field(
        default_factory=list
    )


def main() -> None:
    left = Key("cs", 2)
    right = Key("cs", 2)
    print(left == right, left is right)
    titles = {left: "Trees"}
    titles[right] = "Binary trees"
    print(len(titles), titles[left])
    a = Entry(left, "Trees")
    b = Entry(right, "Binary trees")
    a.notes.append("revise")
    print(b.notes, b.state.value)
    print(State("ready") is State.READY)


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
True False
1 Binary trees
[] draft
True
```

The generated initializer calls `__post_init__` after filling the fields. That gives you a place to check a rule involving several fields. Here you reject chapter zero. Type hints alone cannot express every rule about the meaning of an integer.

The two keys compare equal and have compatible hashes. The dictionary updates one slot. A frozen data class with generated equality normally receives a generated hash too. Every field used for hashing must still support it. Putting a list into a frozen class leaves a list whose contents can change.

The entry is deliberately editable. Its generated equality includes its fields, so two entries with the same key can describe different snapshots. Dictionary keys in this design are always `Key` instances. This avoids depending on the changing title or notes.

The factory argument receives the callable `list`. Each new entry without explicit notes gets a new list. Calling `list()` while defining the class would create a list too early. This is another example of passing a callable to postpone work.

An **enumeration** gives a closed group of named choices. `State.READY` is the member. Its value is the string used at a boundary. Constructing `State` from an unknown value raises an error. Avoid a silent fallback to “ready” when the outside world sends a new status.

### 3 · Supply a lookup without inheritance

Keep `identifiers.py` beside this file. The previous demonstration sits inside a main guard, so importing the key will stay quiet.

**lookup.py**

``` python
from typing import Protocol

from identifiers import Key


class Catalogue(Protocol):
    def find(
        self, key: Key
    ) -> str | None: ...


class Memory:
    def __init__(
        self, rows: dict[Key, str]
    ) -> None:
        self.rows = rows.copy()

    def find(
        self, key: Key
    ) -> str | None:
        return self.rows.get(key)


def display(
    source: Catalogue, key: Key
) -> str:
    title = source.find(key)
    if title is None:
        return "Missing chapter"
    return title.upper()


def main() -> None:
    key = Key("cs", 2)
    source = Memory({key: "Trees"})
    print(display(source, key))
    print(display(source, Key("cs", 3)))


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
TREES
Missing chapter
```

The three dots mark a method whose body the protocol leaves to implementers. The class `Memory` has no reference to `Catalogue`. Strict checking still accepts it at the call site because its method provides the promised operation.

What if the implementation takes only a string? A consumer holding a key must be allowed to pass it. Accepting only a string breaks the promise. What if the implementation always returns a string? That is safe for this consumer. A string is already one of the permitted outcomes.

A useful rule follows. Implementations must handle every input the consumer is entitled to send. Their results must fit inside the set of values the consumer is prepared to receive. Parameter names can matter too when a caller uses keywords.

The dictionary copy prevents a later edit to the caller’s mapping from changing this lookup. A database-backed version might intentionally show new edits on every call. Identical method signatures leave freshness undecided. A useful contract describes timing and failure alongside types.

### 4 · Trace a chain of inherited methods

Inheritance allows a subclass to reuse and extend behaviour. When several parents define the same operation, Python follows the class’s **method resolution order**, abbreviated MRO. A call to `super` continues that order after the class containing the method.

**rendering.py**

``` python
from abc import ABC, abstractmethod


class Renderer(ABC):
    @abstractmethod
    def render(self) -> str:
        raise NotImplementedError


class Text(Renderer):
    def render(self) -> str:
        return "Trees"


class Marked(Text):
    def render(self) -> str:
        return "* " + super().render()


class Numbered(Text):
    def render(self) -> str:
        return "2. " + super().render()


class Combined(Marked, Numbered):
    pass


def main() -> None:
    print(Marked().render())
    print(Combined().render())
    for cls in Combined.__mro__[:4]:
        print(cls.__name__)


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
* Trees
* 2. Trees
Combined
Marked
Numbered
Text
```

The first call goes from `Marked` to `Text`. The same method in the second call goes from `Marked` to `Numbered`. The instance determines which resolution order applies. Calling `Text.render(self)` directly inside `Marked` would skip the numbering behaviour.

The common ancestor appears only once in the resolution order. Python also preserves local parent order where possible. If several bases impose contradictory requirements, class creation can fail. Cooperative multiple inheritance depends on compatible signatures and each participant continuing the chain as intended.

The abstract method prevents ordinary construction of an incomplete renderer. It cannot prove a concrete renderer produces useful text. A subclass can implement the method and still return an empty string. Tests remain responsible for meaning.

For two optional formatting operations, composing ordinary functions could be easier to read. Reach for inheritance when a shared implementation and a stable family relationship repay the cost of tracing the chain.

### 5 · Preserve the result type

Python 3.12 lets you declare a type parameter inside square brackets after a function name. `Sequence` describes an ordered collection you can index. A list or tuple can satisfy that role.

**first_item.py**

``` python
from collections.abc import Sequence
from typing import assert_type

from identifiers import Key


def first[T](
    items: Sequence[T],
) -> T | None:
    return items[0] if items else None


def main() -> None:
    keys = [Key("cs", 2)]
    found = first(keys)
    assert_type(found, Key | None)
    if found is not None:
        print(found.number)
    print(first(("Trees", "Graphs")))
    empty: list[str] = []
    print(first(empty))


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
2
Trees
None
```

The checker infers a different type parameter for each call. The function `assert_type` asks a checker to verify its inference. During execution it simply returns the supplied value. It offers no protection against untrusted input.

Run `uv run mypy --strict first_item.py lookup.py` from this folder. Expect a success message. A checker follows the imported modules as well as the two files you named. A declaration like `found: str = first(keys)` would fail checking even if the program never printed the result.

Strict mode is particularly valuable at boundaries between your own modules. A correctly annotated helper lets its callers discover mistakes without running every path. A dependency that supplies incomplete type information can still leave holes. Keep any necessary exception to checking narrow and explain it where it occurs.

### A design review · A bookmark that survives a rename

A service stores a bookmark as a tuple containing a book title, a chapter title and an offset. The first demonstration looks convincing. The reader opens “Learning Java,” selects “Collections” and saves position 420. The bookmark reopens correctly.

An editor later corrects the book title to “Learning Java, Second Edition.” The content at position 420 is unchanged. A lookup by the old title now fails. You could add a list of former titles, but that would assign historical identity to text chosen for display.

A stable book code fixes the rename problem. A chapter number within the book fixes an ordinary chapter title edit. The user can still lose their place when an editor inserts a new chapter before the bookmarked one. The number that meant collections now means something else.

One solution gives each chapter an independent identifier and stores its position separately. A reorder updates positions without changing identity. This requires a reliable way to recognize a chapter across imports. If the input format has no stable identifiers, the importer may need human help to distinguish a move from a deletion followed by an addition.

A simpler first version could bind bookmarks to a specific book revision. Reordering creates a new revision. An old bookmark can still open the earlier content if you retain it. If you discard old revisions, an explicit “source changed” message is more honest than quietly opening a different paragraph.

The offset has the same problem at a smaller scale. An edit near the beginning can shift every later position. A surrounding quote can help locate the original passage, but the same quote may appear several times. Deciding what to do with an ambiguous match is part of the bookmark contract.

This example puts a useful limit on type design. A frozen key can prevent accidental reassignment. It cannot determine whether a chapter number will still identify the same material tomorrow. A protocol can require a lookup result. It cannot discover which history the application should preserve.

A useful domain model makes the unresolved choice visible. A field named `revision` tells future readers that the source may change. A field named `character_offset` tells them the unit. A class named `Bookmark` alone leaves both decisions unspecified.

### Mutable collections and a misleading substitution

Imagine two types, `Chapter` and its subclass `IllustratedChapter`. A function accepts a list of chapters and appends an ordinary chapter. Passing a list intended to hold only illustrated chapters would allow a plain chapter into that list.

This is why a mutable `list[IllustratedChapter]` cannot generally stand in for a `list[Chapter]` during static checking. The name for this behaviour of a mutable list’s type parameter is **invariance**. The caller needs the collection to preserve its declared element type after the function returns.

A consumer that only reads chapters can accept a `Sequence[Chapter]`. The sequence interface exposes operations for reading items without offering append. A sequence of illustrated chapters can supply everything the reader needs. This safe direction of substitution is called **covariance**.

The distinction affects ordinary API design. A helper that reads titles does not need the power to replace list elements. Accepting a sequence expresses the smaller requirement and allows callers to provide tuples too. A helper that deliberately appends a title should state that it needs a mutable collection.

Be careful about the meaning of read-only. A sequence interface limits operations visible through that reference to a checker. Another reference can still refer to a mutable list and change it. A tuple can prevent changes to its outer structure while containing mutable items. A genuinely independent snapshot requires reasoning about the elements as well.

These questions belong in the same design review as the bookmark. Which pieces can change? Who owns those changes? What stays stable across two calls? A good type signature answers several of them and leaves the remaining promises small enough to describe in words.

### Reading a strict type error

A checker tells you that an item of type `Key | None` has no attribute `number`. The message may look odd because you just defined that attribute. Split the union into two cases. A key has a number. An unsuccessful lookup leaves you with `None`. The checker is asking what the program should do in that second case.

An early return for a missing key can leave the rest of the function working with a definite key. Raising a domain-specific exception can also be right if absence means the caller violated a required precondition. Choose the response by considering what the caller can do next.

A cast that merely tells the checker to assume the result is present leaves the execution unchanged. If the value is actually missing, the eventual attribute access still fails. A well-placed check improves both the static description and the reader’s experience of failure.

## What goes wrong

### Several instances share one notebook

**Clue.** Editing the first entry adds a note to the next one. **Cause.** A list was created in the class body or captured by a shared default. **Repair.** Allocate inside the constructor or use a data-class factory. Test with two live instances.

### The setter never returns

**Clue.** An assignment ends with `RecursionError`. **Cause.** The setter writes through its own public name. **Repair.** Write the checked value to a separate internal attribute. Read that attribute from the getter.

### A frozen key changes underneath you

**Clue.** A field cannot be reassigned, yet items inside it change. **Cause.** Freezing controls ordinary attribute assignment. It leaves referenced objects alone. **Repair.** Use immutable components throughout a key and test hashing with representative values.

### A compatible class fails checking

**Clue.** The checker reports an incompatible method even though the names match. **Cause.** Parameter types, keyword names or a possible missing result differ. **Repair.** Read the method as a promise to callers. Compare both signatures before changing a hint.

## Interview corner

### 1 · Why give an entity a separate key object?

The key has stable value equality and can be used in an index. The entity can change its descriptive fields without changing where the index expects to find it.

### 2 · When would you choose a protocol?

Use one when the consumer needs a small operation that unrelated implementations can provide. An abstract base class becomes useful when implementations also share code or construction rules.

### 3 · What exactly does super choose?

It continues lookup after the current class in the instance’s resolution order. A sibling class can be next in a multiple-inheritance hierarchy.

## Shelf step

Write down which fields survive a rename. For one workable first version, a book has a stable code and a chapter has a number within that book. A section has a position within its chapter. Reordering sections can change position-based identity. Decide now whether that is acceptable for the first version.

Keep a distinction between an absent chapter and a present chapter with no sections. An optional lookup result can represent the first. An empty sequence represents the second. Your eventual HTTP interface can preserve that distinction for readers.

## Recap

- Object identity, equal values and persistent identity answer different questions.
- Route all supported updates through the same invariant checks.
- A data class can generate equality while a factory supplies fresh state.
- Protocols describe operations from the consumer’s point of view.
- Generics carry type information through reusable code.

## Workbook pointer

Exercises: Workbook 1, Chapter 3.
