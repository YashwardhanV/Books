# 1 · The Python mental model {#mental-model}

## What you will build

You ask a program for one reading slip and get two. The extra slip belongs to a book you never selected. By the end of this chapter, you’ll know which line printed it and why the bug disappears on a second import. You’ll turn the same file into a command you can run and a small library you can reuse. Then you’ll swap a title writer for a fake model without changing the code that prints the slip. That gives you a useful habit for AI work. You can check what your program does before spending a minute waiting for a model.

## Java bridge

::: {.bridge}
Think of a Java utility class with a method that formats a heading. Now picture a static initializer that also prints a sample heading. Even a caller interested only in the method might see that sample. Python makes it especially easy to put both pieces of code in the same place.

A **module** is a unit of Python code with its own set of names. For now, one file is one module. A function is a piece of code you can call by name. It can live directly in that file. You can call it through the module’s name, much as you call a static method through a class name.

The analogy has a limit. A Java import lets you use a shorter name in source code. A Python import is an instruction your program executes. On the first ordinary import of a source module, Python runs its top-level code.
:::

## Concepts

### Where execution begins

Suppose you open a teammate’s file. The first line imports a library, a collection of reusable code. The next ten lines define a function. The last line calls it. Where does the program start?

Start at the first line. **Top-level code** means statements that belong directly to the module. Follow those statements in order. An import may take you into another file before you reach line two.

A function definition is itself a statement. When Python reaches `def`, it creates a function object and binds a name to it. The indented body describes what a later call will do. Reading the body immediately can lead you down the wrong path.

One detail will matter in Chapter 2. Some parts of a definition, such as default argument expressions, run when the definition executes. The body still waits for a call. This distinction explains how one list can accidentally survive many calls.

A **script** is code you choose as the starting point for a run. A file can serve as a script today and a module you import tomorrow. Python records that choice in a special name, `__name__`. Read it aloud as “dunder name.” Dunder means double underscore on each side.

When you run `slip.py` directly, Python sets its `__name__` to the string `"__main__"`. When a neighbour imports it as `slip`, the value is `"slip"`. The file can use this difference to decide when to print a demonstration.

### How Python runs the file

In Java, `javac` compiles source to bytecode for the Java Virtual Machine. **Bytecode** is a sequence of instructions for a software machine. 

This chapter uses **CPython**, the standard Python implementation written mainly in C. An implementation is the software that carries out the language rules. CPython checks your source and compiles it into a code object. That object holds bytecode and information needed to run it. The interpreter executes those instructions.

You normally ask for both steps with one command. That convenience can hide the boundary. A missing closing quote near the bottom of a file can prevent the first line from printing. Python could never finish compiling that file. A misspelled name inside an unused function can sit quietly for weeks. Resolving that name may require an actual call.

This gives you a first debugging question. Did Python fail while reading the source, or did it reach an operation it could not perform? The answer tells you whether earlier lines in that file could have run.

On import, CPython can save compiled code in a `.pyc` file inside `__pycache__`. It checks whether cached code is usable before reusing it. This can spare a later process some compilation work. A **process** is a running instance of a program.

The disk cache stores instructions. A second kind of cache holds module objects while a Python process runs. Its name is `sys.modules`. Python normally finds an already imported module there when you import the same name again.

Keep those two caches separate. Start a second process and it may load yesterday’s bytecode. It will still execute the module’s top-level statements on the first import there. That explains how a print can survive a computer restart yet disappear on your second attempt in a notebook.

### What a name holds

In Java, `String title` constrains which references you can assign to `title`. Even when you use `var`, the compiler infers a static type. A later assignment must fit.

In Python, an **object** has an identity, a type and a value. Identity tells you which particular object you have. Type determines the operations it supports. Value describes its contents. Strings, numbers, functions and modules are all objects.

A **binding** associates a name with an object. When Python executes `title = "Queues"`, the name `title` refers to a string. Later, `title = 7` binds that name to an integer. The original string did not turn into a number.

This is **dynamic typing**. During execution, operations use the types of the objects they actually receive. Python permits both assignments. A call to `title.upper()` after the second one fails because an integer has no such method. A method is a function you reach through an object, such as a string.

You can express your intent with a **type hint**, also called an annotation. In `title: str`, the word `str` means a string. A static checker such as mypy reads hints and can flag that assignment before execution. Python itself still permits it during execution.

Use a name that keeps its meaning. Give the title and the chapter number separate names even on a day when you know exactly which is which. Next month, a reader should understand the last line without tracing every reassignment.

### Two ways to change what you see

Suppose your desk and a friend’s desk each have a shortcut to the same document. Editing a paragraph through your shortcut changes what your friend reads. Replacing your shortcut with one to another document leaves your friend reading the original.

That first change is **mutation**. You changed an object in place. The second is **rebinding**. You made one name refer to a different object. Java developers already meet this distinction with two references to the same `ArrayList`.

Python lists are mutable. A list holds a sequence of items, and `append` adds one at the end. Strings are immutable. Once created, a string keeps its value. Calling `strip()` gives you text with whitespace removed from the ends. You must keep the result if you want to use the cleaned text.

The difference matters when a service handles two requests. A list created once at module level may still hold the first reader’s titles when the second reader arrives. The import cache makes that lifetime quite ordinary. A short script that exits after one request can hide the problem completely.

### A promise about behaviour

You need a piece of code that accepts a topic and returns a heading. One version could tidy the topic locally. Another could ask a language model, a program that generates text. A third could always return the same heading for a test.

All three can be **callable**. That means you can use parentheses to ask each of them to do something. A function is callable. An instance of a class can also be callable if the class defines `__call__`.

**Duck typing** means using an object through the behaviour you need. If the operation works, your code can use the object without checking its family tree. A Java interface often expresses a similar promise through an explicit declaration. Python lets the caller rely directly on an operation.

Here the promise has two parts. The writer must accept one string. Its result must be a string we can clean. Merely checking that something is callable proves neither detail. A function that needs two arguments is still callable.

A hint such as `Callable[[str], str]` makes the promise visible. The inner brackets list the input types. The final `str` describes the return value. You can get help from a checker while keeping the flexibility to pass in different objects.

### Five tools, five questions

A **dependency** is software your project needs. A **virtual environment** gives a project its own Python installation context and installed packages. Two projects can then use different versions of the same dependency. Your files and operating system remain shared.

| In Java | In this book | Question |
|:--|:--|:--|
| Maven | uv | How do I prepare and run the project? |
| pom.xml | pyproject.toml | What does it require? |
| Classpath | .venv | Which packages can this run use? |
| Checkstyle | Ruff | What looks wrong in the source? |
| JUnit | pytest | Does the behaviour match the test? |

These are landmarks. An environment also supplies an interpreter entry point. Ruff can both flag issues and format code. A passing style check says little about whether the right heading came out. That is why you’ll use a separate test.

The project file lists the Python version range and the development tools. Its companion, `uv.lock`, records the versions selected during dependency resolution. Resolution means finding versions that satisfy all the requirements together. Keep both files when sharing the project. A teammate can recreate the environment without taking a copy of yours.

## Build it

::: {.stamp}
**Checked: 14 December 2026** · CPython 3.12 and the tools used below. Links to the official references appear after the chapter.
:::

### Set up a small workbench

The companion archive contains `agentic-ai-books`. Inside it, find `book-1/code/ch01`. Extract the archive first. In a terminal, open that folder. A terminal is a window where you type commands. Use this folder for every command below.

Install uv from [Astral’s installation guide](https://docs.astral.sh/uv/getting-started/installation/) if you need it. Reopen the terminal after installation. Run `uv --version`. Expect `uv` and a version number. The examples here used uv 0.13.13.

Run `uv sync --locked`. The first run may download Python and the development tools. A successful run leaves a local `.venv` directory. The lines about installed packages vary with what your machine already has. The lock option asks uv to stop if the project and lock file disagree.

Run `uv run python -V`. Expect `Python 3.12.x`, where the final number can vary. This chapter was tested on 3.12.16. The folder selects the 3.12 series to keep the examples reproducible.

**Reading with only the EPUB?** Create an empty folder and save each named file there as you go. Use `uv run --no-project --python 3.12 python` in place of `uv run python`. The example programs need only the standard library, the modules that come with Python. The final project checks use the companion’s development tools.

### 1 · Catch the extra slip

Save this first version as `draft.py`. The word `def` begins a function definition. A colon opens the body, and four spaces mark the lines inside it. The arrow gives the result type. The word `return` sends that result to the caller. The letter `f` before a quoted string lets you insert a value inside braces.

```python
def label(title: str) -> str:
    return f"Read: {title.strip()}"


print(label("Queues"))
```

Run `uv run python draft.py`.

::: {.output}
**Expected output**

```text
Read: Queues
```
:::

So far, the demonstration works. Now imagine another program wants the formatter for a different book. The following command uses `-c` to execute a short piece of Python supplied as text. The semicolon separates the import from the call.

Run `uv run python -c "import draft as d; print(d.label('Trees'))"` as one command.

::: {.output}
**Expected output**

```text
Read: Queues
Read: Trees
```
:::

The first line appears before your call to `d.label`. Python must finish importing `draft` before it can bind the short name `d` in the caller. The last line of the file prints a demonstration during that import.

A demonstration inside the formatter would produce two slips on every call. Here the extra slip appears once per ordinary first import. That timing is evidence about where to look.

A **side effect** is an observable action beyond returning a value. Printing is one. Writing a file is another. The formatter merely returns a string. Its caller decides to produce a side effect. That decision belongs at the point where somebody actually asked for a demonstration.


### 2 · Give the demonstration a door

Keep the draft so you can reproduce the bug. Save the corrected version as `slip.py`. The function `main` has no useful result to hand back. The hint `-> None` says so. When execution reaches the end of that function, Python returns the special value `None`.

```python
def label(title: str) -> str:
    return f"Read: {title.strip()}"


def main() -> None:
    print(label("Queues"))


if __name__ == "__main__":
    main()
```

Run `uv run python slip.py`.

::: {.output}
**Expected output**

```text
Read: Queues
```
:::

You should see the same line as before. That matters. Someone who runs this file as a command still gets the demonstration.

Now run `uv run python -c "import slip"`. **Expected output** · Nothing prints. Your prompt returns. Both definitions executed. Neither function body ran. The comparison at the bottom is called a **main guard** because it controls entry into the demonstration.

The name `main` itself has no special power here. You could name that function `demo` and call `demo()` under the guard. Python would do the same work. Keeping the familiar name makes the entry point easy to find.

Save this caller beside it as `reader.py`.

```python
import slip


def main() -> None:
    print(slip.label("  Trees  "))


if __name__ == "__main__":
    main()
```

Run `uv run python reader.py`.

::: {.output}
**Expected output**

```text
Read: Trees
```
:::

Follow this run slowly. The starting file has the name `__main__`. Its first line asks Python to load `slip`. Inside that module, `__name__` is `"slip"`. Its guard fails, and control returns to the reader.

The reader then defines its own `main`. Its guard succeeds. The reader calls `slip.label`, gets back a string and prints it once. The spaces inside the original quotes disappear because `strip` returned the cleaned title.

Both files define a function named `main`. Why did one definition survive the other? Each module has its own **namespace**, a collection of names and their bindings. The reader’s `main` and `slip.main` live in different namespaces. You can tell which function you mean by including the module name.

There is a practical design choice here. Put reusable work in functions that accept inputs and return results. Keep the decision to print near the entry point. Tomorrow a web route can use the same result without scraping a terminal.

### 3 · Watch the names move

Save `bindings.py`. Square brackets make a list. When you print a list, Python displays quotes around the strings inside it. Those quotes tell you which characters belong to each item.

```python
def main() -> None:
    desk = ["Queues"]
    saved = desk
    desk.append("Trees")
    print(saved)

    desk = ["Graphs"]
    print(desk)
    print(saved)


if __name__ == "__main__":
    main()
```

Run `uv run python bindings.py`.

::: {.output}
**Expected output**

```text
['Queues', 'Trees']
['Graphs']
['Queues', 'Trees']
```
:::

The first print is the surprise if you read `saved = desk` as a snapshot. At that point there is one list with two names. The call to `append` changes that one list. Either name now shows two titles.

The last two prints exposes a different operation. The brackets around `"Graphs"` create a new list. Only `desk` gets a new binding. The old list remains reachable through `saved`. Nothing copied either list during assignment.

If you really need a snapshot here, `saved = desk.copy()` creates a separate outer list. That is a **shallow copy**. It still refers to the original items. The distinction is harmless for these immutable strings. Later, a list of editable chapter records will require more thought.

One useful review habit follows from this trace. When a function receives a list, ask whether the caller expects to see edits through its own name. A hint describing a list of strings cannot answer that question. A clear function name or a test should.

### 4 · See the instructions before the result

Save `stages.py`. The standard library’s `dis` module lets you inspect CPython instructions. The line starting with `from` brings one function directly into this module’s namespace. The `for` loop visits the instructions in order.

```python
from dis import get_instructions


def twice(n: int) -> int:
    return n + n


def main() -> None:
    print(type(twice).__name__)
    steps = get_instructions(twice)
    for step in steps:
        if step.opname == "BINARY_OP":
            print(step.argrepr)
    print(twice(6))


if __name__ == "__main__":
    main()
```

Run `uv run python stages.py` with the chapter’s CPython 3.12 interpreter.

::: {.output}
**Expected output**

```text
function
+
12
```
:::

The three lines come from three different operations. First, `type(twice)` asks what kind of object the name refers to. The type’s `__name__` is `function`. Notice the missing parentheses after `twice` inside `type`. You handed over the function itself.

Next, `get_instructions` reads the function’s compiled instructions. Each instruction has a name. On this interpreter, `BINARY_OP` represents an operation with two operands. Its displayed argument tells you which operation. The plus sign is visible before you have supplied any number.

Finally, `twice(6)` calls the function. Python binds the local name `n` to the integer six. The addition runs and the caller receives twelve. Each call gets its own local bindings.

Bytecode names can change between Python releases. Keep the version close to a demonstration like this one. For an ordinary business test, check that six becomes twelve. A change to the interpreter’s instruction names should rarely break your application tests.

### 5 · Swap the writer

A title editor wants to compare plain headings with generated ones. An actual model could produce a different sentence on each run. Today you need to know whether the program passes the right topic and cleans the returned text.

A **fake** is a small working substitute for a real component. Ours accepts a topic and builds a predictable heading. It deliberately leaves two spaces at each end. That tiny inconvenience gives the formatter something real to fix.

Save `writers.py` beside `slip.py`. A class describes a kind of object. Calling `FakeModel()` creates an instance. Inside its method, `self` refers to that instance. Chapter 3 covers classes.

```python
from collections.abc import Callable

from slip import label


def plain(topic: str) -> str:
    return topic.strip()


class FakeModel:
    def __call__(
        self,
        topic: str,
    ) -> str:
        title = topic.strip()
        return f"  A guide to {title}  "


def preview(
    topic: str,
    write: Callable[[str], str],
) -> str:
    return label(write(topic))


def main() -> None:
    model = FakeModel()
    print(preview("Trees", plain))
    print(preview("Trees", model))


if __name__ == "__main__":
    main()
```

Run `uv run python writers.py`.

::: {.output}
**Expected output**

```text
Read: Trees
Read: A guide to Trees
```
:::

Read `preview` from the inside out. Python calls the supplied writer with the topic. The writer returns a string. That string becomes the input to `label`. The formatted slip goes back to the caller. Only `main` prints it.

In the first call, the local name `write` refers to `plain`. In the second, it refers to the model instance. Calling that instance runs its `__call__` method. Python supplies `self`, leaving you to provide one topic.

Look closely at `preview("Trees", plain)`. If you wrote `plain()` there, Python would try to run it before entering `preview`. The call would fail because the topic was missing. If you wrote `plain("Trees")`, you would pass its string result. A string cannot take the writer’s place.

Java offers a familiar comparison in `Function<String, String>`. You might pass a method reference and use `apply` inside the consumer. In Python you pass the function object and use ordinary call syntax. The fake class needs no declaration naming the consumer.

You have just used **dependency injection**. That means giving a function the collaborator it needs from outside. Two arguments were enough. The choice of writer stays visible at the call site, and a test can choose its own writer.

The fake proves something quite specific. It shows how this program handles a predictable reply. It tells you nothing about whether a real model understands trees. Later books will separate software checks from evaluations of answer quality.

### 6 · Keep one useful test

Save `test_preview.py`. A test describes an observation that must hold. The `assert` statement checks a condition. Here `==` compares the two strings for equal content, including whitespace.

```python
from writers import FakeModel, preview


def test_title() -> None:
    model = FakeModel()
    actual = preview("Trees", model)
    expected = "Read: A guide to Trees"
    assert actual == expected
```

Run `uv run pytest -q test_preview.py`. The `-q` option asks for less detail.

::: {.output}
**Expected result** · One dot and a summary containing `1 passed`. The elapsed time varies.
:::

pytest looks for test functions with names beginning with `test_` in this file. It calls the function and reports a failure if the assertion fails. Read the test as a small story. Given a predictable writer, when you preview “Trees,” you get exactly one clean slip.

Why compare the entire string? Checking only that the result contains `"Trees"` would miss a lost prefix and stray spaces. Those are two of the few things our formatter is responsible for. An exact comparison is cheap here.

There is also a limit. An unwanted print during import might leave this return value unchanged. The companion suite checks that case by starting another Python process and inspecting its output. A fresh process matters because a previous test may already have imported the file.

Run `uv run pytest -q` for the whole suite. Expect **14 tests passed**. Then run `uv run ruff check .` and expect `All checks passed!`. Finally, `uv run mypy .` should report no issues. The project file enables strict type checking.

### 7 · Use a scratchpad without losing the evidence

Sometimes you want an answer before you know what file to create. Run `uv run python`. After a version banner, Python displays `>>>`. This is the **REPL**, short for read, evaluate, print, loop. It reads an instruction, evaluates it, shows a result when appropriate and waits again.

Here is a complete session. Type the text after each prompt. Lines without prompts show what comes back.

```text
>>> import slip
>>> show = slip.label
>>> show("  Heaps ")
'Read: Heaps'
>>> print(show("Heaps"))
Read: Heaps
>>> show is slip.label
True
>>> exit()
```

The first two lines produce no text. The next expression returns a string. The REPL shows its representation, including quotes. A representation is a form intended for inspection. The explicit `print` writes the string’s contents, so you see no quotes. The final expression checks identity. It confirms that both names lead to the same function object. After `exit()`, you are back at the terminal.

A script usually discards the result of a bare expression. This explains a common first day with Python. You paste a working line from the prompt into a file, run it, and see nothing. Decide where the result should go. Return it, assign it or print it.

**Jupyter** gives you a scratchpad that can keep code, notes and outputs together. A notebook is a document divided into cells. A **kernel** is the running process that executes the code. Several cells can share the names in that process.

For an optional notebook session, use `uv run --with jupyter jupyter lab` from the chapter folder. The first launch may fetch extra packages. Expect a local server to start and a browser tab to open. Open `scratchpad.ipynb` and use its Python kernel. The notebook contains the same investigation as the REPL session. The first cell displays `'Read: Heaps'`. The second prints `Read: Heaps`. The third returns `True`.

Imagine changing the first cell to import a different formatter. The output below the last cell still belongs to the earlier run until you execute it again. Even a deleted cell can leave a name in memory. A notebook page records what you can see. The kernel also remembers what you did.

Before trusting an experiment, restart the kernel and run all cells from the top. Move the behaviour you want to keep into a module. Put one observation about that behaviour into a test. The next person can now reproduce it without reconstructing your afternoon.

## What goes wrong

### A file imports itself by accident

**Clue.** An import reports a partially initialized module. The path in the message points to your own folder when you expected the standard library.

**Cause.** A file called `dis.py` can hide the standard library module that `stages.py` needs. Python searches locations in order. A matching local filename can win.

**Repair.** Rename the local file to something specific, such as `inspect_steps.py`. Start a fresh interpreter and run the command again. If the error remains, follow the paths in the error report to check for two files importing each other.

### A print comes back during the test run

**Clue.** The demonstration appears before a test calls anything. A second import in the same session seems clean.

**Cause.** A top-level call ran during the first import. The module cache then hid the symptom.

**Repair.** Find the first line that performs the action. Move the call under the main guard or into a function reached only from there. Check the import in a fresh process. Deleting `__pycache__` leaves the source of the print untouched.

### The checker is happy, but a title crashes

**Clue.** Python reports `AttributeError` and says an object has no attribute `strip`. An attribute is a named value reached through a dot.

**Cause.** A caller supplied an object without that method. Data from a file may contain a number where you expected a string. A hint alone cannot inspect incoming data.

**Repair.** Find the first place the value entered your program. Inspect its type and decide which values your application accepts. Reject invalid input there. Blindly converting every value to a string can turn missing data into the literal title `"None"`. Chapter 5 will give that boundary a formal contract.

### The terminal and editor disagree

**Clue.** Tests pass under `uv run`, yet your editor reports a missing package or runs another Python version.

**Cause.** The editor and terminal may be using different interpreters. An interpreter can have a perfectly valid set of packages for the wrong project.

**Repair.** In each environment, inspect `sys.executable` after importing `sys`. This value gives the interpreter path on a typical local installation. Choose the interpreter inside the chapter’s `.venv` in your editor. Restart the editor’s Python session and compare the paths again.

### Yesterday’s function survives an edit

**Clue.** Running the file shows your correction. A notebook still produces the old heading.

**Cause.** The kernel has already imported the module. A separate name such as `show` can also keep the old function object alive.

**Repair.** Restart the kernel and run all cells in order. If the old result survives, inspect `slip.__file__`. That path tells you which copy of this source module the kernel loaded.

## Interview corner

### 1 · Does Python compile your code?

CPython normally compiles source to bytecode and executes it with an interpreter. An import may reuse valid cached bytecode. The module’s top-level code still runs on an ordinary first import in a new process.

### 2 · Why keep a main guard if you already have a main function?

Defining `main` creates a function object. Calling it performs the work. The guard limits that call to runs where the module is the entry point. Other top-level statements still execute on import.

### 3 · Can you combine duck typing with static checking?

Yes. A consumer can request one operation through a hint such as `Callable[[str], str]`. A checker can accept both a suitable function and a callable instance. At runtime, Python attempts the call on whichever object arrives.

## Shelf step

Shelf will eventually answer questions about your own study books and cite the sections it used. Its first version stores books, chapters and sections. It has no reason to call a model yet.

For this first step, keep a design note in your own Shelf project. Give the future importer two ways to enter. A command will ask for an import. A web request will later ask for the same work. Both should be able to reuse the code that reads a heading.

The first acceptance rule fits in a sentence. **Importing the heading reader leaves the terminal, your books and the database untouched.** The command decides when work begins. A test can check the quiet import before the database even exists.

The slip formatter is a teaching example. Keep Shelf’s implementation in your own words and code. In the next chapter, you’ll have the collections and string operations to describe what a heading contains.

## Recap

- CPython can compile a whole file before its first statement runs.
- A name refers to an object. Rebinding one name leaves other names alone.
- An import executes top-level code on the first ordinary load. A guard keeps the demonstration separate.
- A function and a callable instance can satisfy the same promise.
- A fresh process exposes startup behaviour that an interactive session can hide.

## Workbook pointer

Exercises: Workbook 1, Chapter 1.

