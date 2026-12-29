# 5 · Pydantic and data contracts

## What you will build

Two clients send nearly identical chapter descriptions. One uses a number for the chapter position. The other sends the string `"2"` and quietly misspells the title field. You’ll define what the service accepts, explain failures down to a nested field and publish a machine-readable description of a valid message. You’ll also keep configuration separate from the message itself.

## Java bridge

> Picture a Java request object populated by Jackson and checked with Jakarta Bean Validation. Pydantic combines parsing and validation inside a model that also supplies serialization and schema methods. Java’s `@NotBlank` conveys more than a string type. A Python hint alone also leaves the meaning of “valid title” open.
>
> A Pydantic model can convert some inputs before checking the resulting values. Decide when the convenience is worth it. An HTML form often supplies numbers as text. A JSON client can send a real number.

## Concepts

### The boundary has two sides

A **data contract** tells producers what they may send and consumers what they can rely on after acceptance. It covers field names, types, required values and rules that involve several fields. It should also explain how the receiver reports a failure.

Inside a correctly typed function, working with an integer is straightforward. Outside your process, a stranger may send a string, a boolean, an empty value or a million-digit number. Even a well-meaning teammate can use an older field name. These disagreements belong at the boundary.

The first boundary is syntax. JSON is a text format with objects, arrays, strings, numbers, booleans and null. A missing closing brace makes a message invalid before you reach the chapter rule. The second boundary is shape. A valid JSON array can still be the wrong shape for an endpoint expecting an object.

The third boundary is meaning. Chapter numbers must be positive. A section range must end at or after its starting line. The fourth boundary is state outside the message. An otherwise perfect chapter may refer to a book that does not exist. A model can handle local structure and meaning. The service and database must handle facts that live elsewhere.

A useful request path keeps these decisions distinct. Parse the incoming message once. Pass the accepted model to ordinary code. Consult the database where you need current state. Construct an output model containing only what the reader should receive.

### Required, nullable and omitted

The declaration `subtitle: str | None` permits text or a null value. In Pydantic v2, the field is still required without a default. Adding `= None` lets a client omit it. Now a missing field and an explicit null can produce the same Python value.

That difference matters for updates. Consider a service that allows readers to revise a subtitle. An omitted subtitle might mean “keep the existing text.” An explicit null might mean “clear the subtitle.” An empty string could be invalid. Three messages can ask for three different actions.

Pydantic tracks the fields explicitly supplied by a caller. A dump using `exclude_unset=True` can preserve that distinction. Using `exclude_none=True` instead may remove a deliberate request to clear a field. Choose the serialization option that matches your update semantics.

A default is part of the contract too. By default, ordinary model defaults may bypass validation. A field declared as a positive number with a default of zero can therefore surprise you. Choose a valid default and enable default validation where you want that guarantee checked.

### Conversion is a policy

A tolerant integer field may accept `"2"` and produce the integer two. A strict integer field rejects that spelling. Both modes deliver a validated integer when successful. The difference lies in the input they admit.

Strictness can be set for a field, a model or a validation call. A field-level rule helps when only a particular value needs exact typing. A strict model gives an entire request a consistent starting policy. Some types behave differently for raw JSON because JSON lacks native objects such as dates. Test the actual input route.

Unknown fields deserve a decision of their own. Ignoring them can make a public reader tolerant of new data. Rejecting them can save a writer from believing an update succeeded when the field was misspelled. A public output model can evolve separately from an internal storage record.

For a short-lived import tool, a precise early failure is often kinder than a guessed conversion. For an old client with a documented legacy spelling, a narrow compatibility layer can normalize that spelling before validation. Record which rule you chose and when you can remove it.

## Build it

**Checked: 14 December 2026** · Chapter folder `ch05`

### 1 · Describe a nested request

Pydantic’s `BaseModel` reads annotated fields and constructs a validator. The `Field` helper attaches constraints. A **nested model** is a model used as a field type inside another model. Our example describes an extract from a printed reading packet.

**packet.py**

``` python
from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
)


class Contract(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
        validate_default=True,
    )


class Part(Contract):
    title: str = Field(
        min_length=1, max_length=80
    )
    page: int = Field(ge=1, strict=True)


class Packet(Contract):
    code: str = Field(
        pattern=r"^[a-z]{2,8}$"
    )
    parts: list[Part] = Field(
        min_length=1
    )


def main() -> None:
    raw = (
        '{"code":"cs","parts":['
        '{"title":"  Trees ","page":2}]}'
    )
    packet = Packet.model_validate_json(
        raw
    )
    print(packet.parts[0].title)
    print(type(packet.parts[0]).__name__)
    print(packet.model_dump_json())


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
Trees
Part
{"code":"cs","parts":[{"title":"Trees","page":2}]}
```

The two adjacent string literals inside parentheses form one input string. Python joins those literal pieces while compiling the source. The model receives ordinary JSON, with extra spaces inside the title.

The base class supplies the same policy for both levels. The code must contain two to eight lowercase ASCII letters. The pattern anchors describe the beginning and end. The part title is stripped before the length check. The page must be an integer greater than or equal to one.

The parsed result contains an actual `Part` object. A function receiving a packet can use `packet.parts[0].title`. The minimum collection length makes the first item available immediately after validation. Later code can still mutate the list. A contract at construction time does not automatically protect every future change.

If you already have a dictionary, use `Packet.model_validate`. For raw JSON text or bytes, `model_validate_json` accepts the serialized form. Passing a JSON string to the dictionary-oriented route can give a confusing shape error. Be explicit about which stage owns decoding.

### 2 · Report the path to a bad value

An error that says “invalid integer” helps little when a document has thousands of numbers. Pydantic supplies a location path for each failure. The path includes array positions, which start at zero.

**explain.py**

``` python
from pydantic import ValidationError

from packet import Packet


def main() -> None:
    raw = {
        "code": "cs",
        "parts": [
            {
                "title": "Trees",
                "page": 2,
            },
            {
                "title": " ",
                "page": "3",
                "pgae": 3,
            },
        ],
    }
    try:
        Packet.model_validate(raw)
    except ValidationError as exc:
        for err in exc.errors():
            path = ".".join(
                map(str, err["loc"])
            )
            print(path, err["type"])


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
parts.1.title string_too_short
parts.1.page int_type
parts.1.pgae extra_forbidden
```

Follow the first location. Enter `parts`, select element one and look at its title. A human-facing message could say “Part 2 has a blank title.” Keep the zero-based path available for the editor that highlights the field.

The other errors explain independent problems. Strictness rejects the text page. The unknown key looks like a typo. A client can repair all three without repeating the request three times.

The code prints a path and an error category. A complete error object may include the submitted input. Sending the entire error object to a shared log could record private notes. Keep enough information to diagnose the failure while leaving the original text with its owner.

A service that promises a stable error format should own its outward categories. A library version can change wording or add implementation detail. Translate the few categories your clients act on. Keep a general fallback for other failures.

### 3 · Check a relationship between fields

A starting page and a finishing page can each be positive while describing an impossible interval. A model validator running after field validation receives a constructed instance with typed values.

**interval.py**

``` python
from typing import Self

from pydantic import (
    Field,
    ValidationError,
)
from pydantic import model_validator

from packet import Contract


class Span(Contract):
    start: int = Field(ge=1, strict=True)
    end: int = Field(ge=1, strict=True)

    @model_validator(mode="after")
    def in_order(self) -> Self:
        if self.end < self.start:
            raise ValueError(
                "end precedes start"
            )
        return self

    @property
    def length(self) -> int:
        return self.end - self.start + 1


def main() -> None:
    print(Span(start=4, end=4).length)
    try:
        Span(start=5, end=4)
    except ValidationError as exc:
        print(exc.errors()[0]["type"])


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
1
value_error
```

The result for a one-page span exposes an important convention. Printed page ranges usually include both endpoints. Python slicing excludes the right boundary for a forward slice. Converting a one-based inclusive range to a slice of a page list therefore uses `pages[start - 1:end]`.

The validator returns the instance so later validation can continue with it. The annotation `Self` means an instance of the current class, including the appropriate subclass when inherited. Raising `ValueError` gives Pydantic a validation failure to collect. An unexpected programming error should remain visible to the developer.

A rule that depends on another row in the database belongs elsewhere. Two requests can both check that a key appears unused and then attempt to write it. Only a suitable database constraint can settle that race reliably.

### 4 · Preserve the meaning of an update

This program compares three legitimate inputs. Each output displays only the fields explicitly supplied. A normal Python dictionary uses `None`, while JSON uses `null`.

**patch_title.py**

``` python
from pydantic import Field

from packet import Contract


class Edit(Contract):
    subtitle: str | None = Field(
        default=None, min_length=1
    )


def main() -> None:
    for raw in [
        "{}",
        '{"subtitle":null}',
        '{"subtitle":"  BSTs  "}',
    ]:
        change = (
            Edit.model_validate_json(raw)
        )
        print(
            change.model_dump(
                exclude_unset=True
            )
        )
        print(
            change.model_dump_json(
                exclude_unset=True
            )
        )


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
{}
{}
{'subtitle': None}
{"subtitle":null}
{'subtitle': 'BSTs'}
{"subtitle":"BSTs"}
```

The Python representation is ready for other local functions. The JSON string is ready to send as text. A third option, `model_dump(mode="json")`, produces Python containers with JSON-compatible values. That distinction matters for dates, identifiers and other types that require conversion.

A common double-encoding bug starts with a valid JSON string. A web framework then serializes the string again. The client receives quoted text containing escaped quotes where it expected an object. Pass the model or its dictionary to a framework that already owns JSON serialization.

When applying an update to an existing model, validate the combined state if fields depend on each other. An individually valid new end page might now precede the stored start page. A partial update cannot prove a rule that depends on values it never saw.

### 5 · Publish a description of the contract

**JSON Schema** is a machine-readable vocabulary for describing acceptable JSON. It can specify required fields, numeric bounds, array items and many other rules. The following program reads a few meaningful pieces instead of printing the entire document.

**schema_view.py**

``` python
from packet import Packet


def main() -> None:
    schema = Packet.model_json_schema()
    print(schema["required"])
    parts = schema["properties"]["parts"]
    print(parts["minItems"])
    print(parts["items"]["$ref"])
    fields = schema["$defs"]["Part"][
        "properties"
    ]
    print(fields["page"]["minimum"])
    print(schema["additionalProperties"])


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
['code', 'parts']
1
#/$defs/Part
1
False
```

The reference points to a reusable definition inside the document. A client that understands references can discover the shape of each item. This is the foundation for the API description in Chapter 9 and for describing tool inputs in later books.

There is an important limit. The handwritten ordering rule in `Span` involves arbitrary Python code. Generating a schema cannot automatically translate every such rule. A client might satisfy the published field bounds and still fail server validation. Keep the final validator authoritative.

For generated model output, a schema can guide the shape of a reply. A valid page number can still point to the wrong page. Separating structural validity from factual correctness will matter when you start judging answers against source material.

### 6 · Load configuration once

A service also receives inputs from its environment. A local `.env` file holds name and value pairs for development. A settings class gives those strings a typed interpretation. In this example a temporary file supplies a local batch size. The program never writes to your project’s own configuration.

**configuration.py**

``` python
from contextlib import chdir
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from pydantic import Field
from pydantic_settings import (
    BaseSettings,
)
from pydantic_settings import (
    SettingsConfigDict,
)


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="ROOM_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )
    batch: int = Field(
        default=10, ge=1, le=100
    )


def main() -> None:
    with TemporaryDirectory() as folder:
        path = Path(folder) / ".env"
        path.write_text(
            "ROOM_BATCH=12\n",
            encoding="utf-8",
        )
        with (
            chdir(folder),
            patch.dict(
                "os.environ",
                {},
                clear=True,
            ),
        ):
            print(Settings().batch)
            with patch.dict(
                "os.environ",
                ROOM_BATCH="8",
            ):
                print(Settings().batch)


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
12
8
```

This single-threaded example temporarily changes the working directory. Avoid that process-wide change in a concurrent service. The temporary environment keeps the demonstration independent of your own settings. For these default sources, an environment variable takes priority over the corresponding dotenv entry. An explicit constructor value normally takes priority over both.

The batch field allows conversion because environment variables arrive as strings. The strict page field earlier answered a different question about JSON. Using the same policy everywhere would make at least one boundary inconvenient.

Construct settings near startup and pass the resulting values to consumers. A function that quietly rereads the environment on each call can change behaviour midway through a job. It also makes a failing test harder to reproduce. Keep real credentials outside source control and provide an example configuration containing only harmless placeholders.

### A contract review · Two clients, one update

A mobile client displays a reading packet with a title and an optional subtitle. A second client allows an editor to change both. The old mobile client knows only the title. It submits the complete form it understands whenever the reader corrects a spelling mistake.

Suppose the server converts every missing subtitle into `None` and writes the entire model back to the database. A reader correcting a title on the old client can erase a subtitle supplied by an editor. Every field type was valid. The server chose the wrong meaning for omission.

A partial-update contract can avoid that failure. The old client supplies a title and omits the subtitle. The server applies only supplied fields. A newer editor can deliberately clear the subtitle with an explicit null. The two requests now have distinguishable meanings even when the in-memory default is the same.

There is still a race. The old client may have fetched its title before the editor corrected a separate spelling error. An unconditional update could overwrite the newer correction. A version number gives the client a way to say which state it edited. The server can reject a stale update and invite a refresh.

The model can require a positive version. Comparing that version with current storage must happen as part of the write decision. Reading the version in one request and writing unconditionally later would leave the race open. This is another example of a rule that crosses the model boundary.

A migration plan should describe which clients can read the new output. Adding a field is often compatible with consumers that ignore unknown keys. A consumer configured to reject every unknown field may break on the same addition. Strictness useful for inbound writes can have an entirely different effect on a reader of external responses.

Imagine renaming `page` to `start_page` to prepare for multi-page sections. A transition might accept the old spelling temporarily and publish the new one. Decide what happens when both names appear and disagree. Silently choosing one can hide a client bug. Rejecting conflicting values gives the producer a clear way to repair the request.

A generated schema is also a published artifact. Compare the required fields and allowed values between releases. Changing an optional field to required can break existing producers. Adding a new enum member can surprise a reader whose code handles every old case explicitly. Examples from old clients make useful compatibility tests.

### What validation costs

Validating a large nested object creates model instances, processes strings and may build a substantial error report. The right place to optimize depends on the observed workload. A timing measurement on one tiny valid message tells you little about a large malformed document.

Bound the size of the incoming request before treating field limits as protection against every large input. A field with a maximum text length still needs the surrounding request to arrive and be parsed. A deeply nested or extremely wide structure can cost work even when it eventually fails validation.

A service can cap the number of parts and the length of each title. A transport or server layer can limit total request bytes. An importer can limit total sections or stop accepting more detailed errors after a threshold. These limits answer different resource questions and should have understandable failure messages.

Resist a shortcut that constructs models without validation solely because the method sounds faster. A trusted internal path may already have strong guarantees, but a future caller can reuse that shortcut for external data. Measure real costs first. Keeping one visible validation boundary usually simplifies both testing and debugging.

When a validated message crosses another trust boundary, the next system still has its own obligations. A prior producer can have a different version, a different policy or a damaged record. The service accepting the data remains responsible for the guarantees it publishes.

### Check a contract from both directions

One practical test starts with a valid packet, serializes it to JSON and validates the result again. Compare the reconstructed fields with the original validated values. This catches accidental changes in field names, omitted required information and surprising representations. The comparison should use the cleaned title because trimming was a declared part of the input policy.

A second test begins outside Python. Keep a tiny sample message from the client’s documented format. Validate it directly and compare the model with the meaning the client intended. A round trip alone could miss a mistake shared by your own serializer and parser. An independent sample gives you evidence from the other side.

The two tests also reveal where preserving bytes would be a separate requirement. Reordering JSON keys or changing indentation can leave a packet’s meaning untouched. If an application needs to reproduce the exact original submission, retain that source explicitly under an appropriate storage policy. A validated model generally represents the accepted meaning.

One last comparison belongs at the output boundary. Verify the complete set of public keys for a representative response. A test checking only that the title exists could miss a newly exposed internal note. A small explicit response model and a focused assertion protect the same promise from different directions.

## What goes wrong

### A nullable field is still required

**Clue.** Sending an empty object produces a missing-field error. **Cause.** The annotation allows null but supplies no default. **Repair.** Give the field a default when omission is intentional. Keep it required when callers must explicitly acknowledge the absence.

### A number enters as a boolean

**Clue.** A page unexpectedly becomes one. **Cause.** A permissive conversion accepted a boolean. **Repair.** Require a strict integer and test JSON values `true`, `1` and `"1"` separately.

### A generated client accepts an impossible range

**Clue.** Each endpoint satisfies its numeric bounds but the server rejects the pair. **Cause.** The schema describes the fields more completely than their relationship. **Repair.** Document the cross-field rule and keep a server-side validator.

### A local setting appears to have no effect

**Clue.** Editing the dotenv file leaves the batch size unchanged. **Cause.** A higher-priority environment variable overrides the file, or the process started in another directory. **Repair.** Inspect the working directory and the presence of the specific variable. Avoid dumping the entire environment.

## Interview corner

### 1 · Why use Pydantic when mypy already passes?

The checker examines code using declared types. The validator examines values that actually arrive. A remote client can send a malformed request regardless of how well your own functions are annotated.

### 2 · Can you trust a validated object forever?

Mutable fields can change after construction. Use carefully controlled updates, immutable components where practical and fresh validation at boundaries where the state may have changed.

### 3 · What does a generated schema guarantee?

It describes the constraints it can express. It supplies no guarantee that a particular message is true, authorized or consistent with current database state.

## Shelf step

Specify separate input and output shapes. A book import can include raw Markdown and a stable book code. A list response may need only identifiers and titles. Keeping separate shapes prevents a catalogue request from accidentally returning an entire private document.

Decide how you will describe invalid source material. A nested path identifies a field in the request. A line number identifies a location inside the book. A useful error can include both without echoing the full text.

## Recap

- Validate where outside values enter the application.
- Required, nullable and omitted describe separate choices.
- Field constraints and whole-model checks cover different rules.
- Choose Python containers or JSON text according to the next consumer.
- Load settings with a deliberate source order and typed limits.

## Workbook pointer

Exercises: Workbook 1, Chapter 5.
