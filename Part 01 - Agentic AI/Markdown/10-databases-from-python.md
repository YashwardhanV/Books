# 10 · Databases from Python

## What you will build

A librarian saves a reading packet with three entries. Two succeed and the third violates a rule. Readers should see the previous complete packet until the replacement is ready. You’ll reproduce that failure, inspect what survives a rollback and compare direct SQL with SQLAlchemy’s session model. Then you’ll evolve the schema with Alembic and define the evidence needed to finish Shelf v0.

## Java bridge

> Psycopg plays a role close to a JDBC driver. You obtain a connection, send a statement with parameters and read rows. SQLAlchemy Core adds a toolkit for constructing SQL and managing connections. Its object-relational mapper, or ORM, gives you mapped classes and a session, with similarities to JPA and its persistence context.
>
> An SQLAlchemy engine is a long-lived source of connections. A session represents a shorter conversation about work. Using one global session for every request would share mutable transaction state across callers.

## Concepts

### The smallest change that should survive

A **transaction** groups operations into a unit of work. A commit makes its changes permanent according to the database’s durability settings. A rollback abandons the transaction’s changes. Atomicity means the group takes effect as a whole or leaves none of its transactional changes behind.

Imagine a complete packet containing an old title and two entries. A replacement changes the title, removes the entries and adds three new ones. If you commit the removal before checking the last new entry, a failure leaves a damaged packet. Every individual statement could be technically valid. The boundary around them was wrong.

Start from the user’s promise. After a successful replacement, readers see the new packet. After a failed replacement, they can still open the previous one. That promise determines which writes must share a transaction. It also determines when a success event may be recorded.

A database rollback affects changes inside that database transaction. It cannot retract a notification already sent to another service. PostgreSQL sequence numbers can also advance across a rollback. An unused identifier in a sequence therefore tells you little about whether a business record disappeared.

### Constraints outlast callers

A **primary key** uniquely identifies a row and excludes nulls. A **foreign key** requires a matching referenced row for a non-null reference. A **unique constraint** prohibits duplicate combinations according to its database semantics. A **check constraint** rejects rows when its expression evaluates to false.

A check that requires a positive position still needs a non-null rule if nulls are forbidden. SQL uses a third truth state, unknown. A comparison involving a null can yield unknown instead of false. A positive check alone may therefore admit a missing value.

Suppose every packet has numbered entries. The pair of packet identifier and position must be unique. Position one can occur in two separate packets. A uniqueness rule on position alone would prohibit a valid second packet. A rule on the title would prevent two independent entries from sharing a heading.

Why enforce the same condition in Python and the database? Python can give a reader an early, field-specific explanation. The database protects the stored state against competing requests, other programs and future code paths. A check performed before the transaction cannot see every write that might race with it.

### Follow the layers

A **driver** implements the database communication protocol for Python callers. Psycopg 3 provides Python connections and cursors for PostgreSQL. A cursor executes statements and fetches results. A connection owns the transaction shared by its cursors unless you deliberately choose another mode.

SQLAlchemy’s **dialect** handles differences between database systems and drivers. An engine combines a dialect with connection management. A connection pool holds reusable connections so a new request need not establish a new database connection each time.

An ORM mapping associates a Python class with a table and attributes with columns. A **session** tracks objects and pending changes. During a flush, it issues SQL to bring those changes into the current transaction. A commit completes the transaction. You can flush successfully and still roll back later.

A session also keeps an **identity map**. Within one session, a particular mapped class and primary key normally correspond to one live Python instance. Loading the same row twice can return that instance. A second session can represent the same row with a different object.

A **migration** is a versioned change to the database schema. Changing a Python class changes the code. It does not automatically rewrite an existing table or supply values for old rows. Alembic records an ordered history of changes so an existing database can move from one supported shape to another.

## Build it

**Checked: 14 December 2026** · Chapter folder `ch10`

### 1 · Start a disposable PostgreSQL database

**Runs on your machine.** The following path uses Docker with the Compose plugin. Work in a fresh Chapter 10 directory. Use a dedicated local practice database throughout. The examples create tables and the migration demonstration changes their schema. Keep them separate from any database containing real work.

A container runs a packaged database server. A named volume keeps its data when that container is replaced. The port mapping below exposes PostgreSQL only through your own machine’s loopback address. The host port is 55432. Inside the container, the server listens on its ordinary port, 5432.

Create a local `.env` file with a single setting named `POSTGRES_PASSWORD`. Choose a fresh random value for this practice database. For a portable value, use letters and digits. Keep the file out of Git. The example reads the value from configuration and never prints it.

Save this file as `compose.yaml`. The database image uses the PostgreSQL 16 series. The named volume mounts the data directory for that series.

``` yaml
services:
  db:
    image: postgres:16
    environment:
      POSTGRES_USER: student
      POSTGRES_DB: reading
      POSTGRES_PASSWORD: >-
        ${POSTGRES_PASSWORD:?}
    ports:
      - "127.0.0.1:55432:5432"
    volumes:
      - type: volume
        source: reading_data
        target: /var/lib/postgresql/data
    healthcheck:
      test:
        - CMD
        - pg_isready
        - "-U"
        - student
        - "-d"
        - reading
      interval: 3s
      timeout: 3s
      retries: 20
volumes:
  reading_data:
```

Run `docker compose up -d --wait`, followed by `docker compose ps`. **Expected result** · The database container is running and healthy. The initial image download can take longer than later starts. If another service uses port 55432, change the host port and both Python connection descriptions below.

The official image uses the initialization settings when it first creates an empty data directory. Editing the password variable later does not automatically change an existing database role. This explains why a container can look healthy while a new client cannot authenticate.

When you finish the chapter, `docker compose down` stops the services and removes their containers while retaining this named volume by default. A later start can reuse the data. Treat removal of the volume as deletion of the database.

### 2 · Make the transaction visible with Psycopg

**Runs on your machine.** Save the following program as `direct.py`. It creates a temporary table scoped to the connection. Its rows disappear when that connection closes. The explicit transaction blocks make the two decisions easy to find.

``` python
import os

import psycopg
from dotenv import load_dotenv
from psycopg.errors import (
    UniqueViolation,
)


def main() -> None:
    load_dotenv()
    with psycopg.connect(
        host="127.0.0.1",
        port=55432,
        dbname="reading",
        user="student",
        password=os.environ[
            "POSTGRES_PASSWORD"
        ],
        connect_timeout=5,
        autocommit=True,
    ) as conn:
        conn.execute(
            "CREATE TEMP TABLE demo ("
            "pos integer PRIMARY KEY, "
            "title text NOT NULL)"
        )
        insert = "INSERT INTO demo VALUES (%s, %s)"
        with conn.transaction():
            conn.execute(
                insert,
                (1, "Reader's guide"),
            )
        try:
            with conn.transaction():
                conn.execute(
                    "DELETE FROM demo"
                )
                conn.execute(
                    insert, (1, "New")
                )
                conn.execute(
                    insert,
                    (1, "Conflict"),
                )
        except UniqueViolation:
            print(
                "replacement rolled back"
            )
        rows = conn.execute(
            "SELECT pos, title FROM demo ORDER BY pos"
        ).fetchall()
        print(rows)


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
replacement rolled back
[(1, "Reader's guide")]
```

The connection runs in autocommit mode so statements outside an explicit transaction stand on their own. The first explicit block stores the original row. The second removes that row, inserts a replacement and violates the primary key. The context manager rolls back the entire second block when the exception escapes it.

The original title contains an apostrophe. Psycopg receives the SQL and the tuple of values separately. Leave the placeholders unquoted. The driver adapts the values to the database protocol. Python’s percent formatting and f-strings do not belong in this value-binding step.

An identifier such as a table name plays a different role from a value. A value placeholder cannot stand in for a table name. Prefer a fixed set of known queries. When identifier composition is necessary, use the driver’s dedicated SQL composition facilities with allowed identifiers.

With the usual Psycopg default of autocommit disabled, even an ordinary query can begin a transaction. Starting a transaction context inside an existing transaction can create a savepoint. A **savepoint** lets you roll back a portion of the current transaction. Releasing it leaves the outer transaction responsible for the final commit.

This distinction matters in tests. A helper can appear to commit while an enclosing fixture later rolls the surrounding transaction back. Decide which layer owns the final outcome. Keep ordinary helpers unaware of commit policy unless performing a complete transaction is their stated job.

### 3 · Compare object state with durable state

You can run the next three examples without Docker. They use SQLite in memory through SQLAlchemy 2.0. The examples exercise mapping, session behaviour and transaction boundaries. Database-specific locking, SQL and concurrent behaviour still need PostgreSQL checks.

The class `Base` provides the declarative mapping machinery. The `Mapped` annotations describe attributes managed by the ORM. A mapped column describes the corresponding storage. The table has a unique position within each packet and a separate primary key for each entry.

**entries.py**

``` python
from sqlalchemy import (
    CheckConstraint,
    UniqueConstraint,
)
from sqlalchemy import (
    String,
    create_engine,
    select,
)
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
)
from sqlalchemy.orm import (
    Session,
    mapped_column,
)


class Base(DeclarativeBase):
    pass


class Entry(Base):
    __tablename__ = "packet_entry"
    __table_args__ = (
        UniqueConstraint(
            "packet", "position"
        ),
        CheckConstraint("position > 0"),
    )
    id: Mapped[int] = mapped_column(
        primary_key=True
    )
    packet: Mapped[str] = mapped_column(
        String(30)
    )
    position: Mapped[int]
    title: Mapped[str] = mapped_column(
        String(100)
    )


def main() -> None:
    engine = create_engine(
        "sqlite+pysqlite:///:memory:"
    )
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        with session.begin():
            row = Entry(
                packet="A",
                position=1,
                title="SQL",
            )
            session.add(row)
            print(
                "pending", row.id is None
            )
            session.flush()
            print("id", row.id)
            same = session.get(
                Entry, row.id
            )
            print(
                "same object",
                same is row,
            )
    with Session(engine) as other:
        stmt = select(
            Entry.title
        ).order_by(Entry.position)
        print(list(other.scalars(stmt)))
    engine.dispose()


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
pending True
id 1
same object True
['SQL']
```

Creating the engine describes how to obtain connections. Creating tables through metadata is convenient for a fresh disposable database. It does not upgrade an existing table to match changed Python declarations. Use the migration history for an application with existing data.

The object acquires an identifier during the flush. Before that, the generated field has no assigned database value. This is a practical example of an object passing through a lifecycle where its Python annotation describes the normal loaded value. Avoid using generated identifiers before the operation that supplies them.

The lookup inside the first session returns the same Python object. The query in the second session checks a different property. It verifies that the committed title is visible through another unit of work. Keeping both observations prevents a common false conclusion about persistence.

The session normally expires loaded state after commit. A later attribute access may trigger a fresh query while the session is open. Closing a session detaches its objects. If you still need fields for a web response, materialize the required response data while the session can supply it. Avoid surprise database calls during serialization.

### 4 · Prove a failed replacement preserves the old entry

Use the mapped class from the previous file. This example opens a transaction for the whole replacement. Notice where the handler sits relative to the context manager.

**replace_packet.py**

``` python
from sqlalchemy import (
    create_engine,
    delete,
    select,
)
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from entries import Base, Entry


def item(n: int, title: str) -> Entry:
    return Entry(
        packet="A",
        position=n,
        title=title,
    )


def main() -> None:
    engine = create_engine(
        "sqlite+pysqlite:///:memory:"
    )
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        with session.begin():
            session.add(
                item(1, "Original")
            )
        try:
            with session.begin():
                session.execute(
                    delete(Entry).where(
                        Entry.packet
                        == "A"
                    )
                )
                session.add_all(
                    [
                        item(
                            1,
                            "New first",
                        ),
                        item(
                            2,
                            "New second",
                        ),
                        item(
                            2,
                            "Duplicate",
                        ),
                    ]
                )
                session.flush()
        except IntegrityError:
            print("rejected")
    with Session(engine) as check:
        query = select(
            Entry.title
        ).order_by(Entry.id)
        print(list(check.scalars(query)))
    engine.dispose()


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
rejected
['Original']
```

The second transaction attempts a delete and three inserts. The last two entries compete for the same position. When the flush fails, the transaction manager sees the exception and rolls back. The new session reads the original row.

A weaker test might check only that an exception occurred. A broken implementation could commit the deletion, attempt the inserts in a second transaction and still raise the expected error. The final read distinguishes those implementations. Use a fresh session so the observation depends on database state.

If you handle a failed flush manually outside a transaction context, roll back the session before attempting more work. The database may already have rejected the transaction. The session also needs its own state restored to a usable boundary.

This example catches the general integrity exception because the demonstration deliberately creates one conflict. A production service should distinguish the constraint it understands from unexpected integrity failures. Mapping every constraint failure to “duplicate title” can send readers in the wrong direction.

### 5 · Page through a stable order

Suppose your client requests two entries at a time. The database may return matching rows in any order unless you specify one. Even an order by title can leave ties. A **cursor** for pagination identifies where to resume within an agreed ordering. Here a packet’s position is unique, so it provides a simple cursor.

**pages.py**

``` python
from sqlalchemy import (
    create_engine,
    select,
)
from sqlalchemy.orm import Session

from entries import Base, Entry


def page(
    session: Session,
    after: int,
    size: int,
) -> list[Entry]:
    query = (
        select(Entry)
        .where(Entry.packet == "A")
        .where(Entry.position > after)
        .order_by(Entry.position)
        .limit(size)
    )
    return list(session.scalars(query))


def main() -> None:
    engine = create_engine(
        "sqlite+pysqlite:///:memory:"
    )
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        with session.begin():
            for n in [4, 1, 7, 2]:
                session.add(
                    Entry(
                        packet="A",
                        position=n,
                        title="X",
                    )
                )
        first = page(session, 0, 2)
        second = page(
            session,
            first[-1].position,
            2,
        )
        print(
            [x.position for x in first]
        )
        print(
            [x.position for x in second]
        )
    engine.dispose()


if __name__ == "__main__":
    main()
```

**Expected output**

``` text
[1, 2]
[4, 7]
```

The second query starts strictly after the last observed position. Gaps between positions cause no difficulty. A real client must handle an empty first page before looking up its final item. If the ordering uses several fields, include a tie-breaker and carry the complete ordering key in the continuation.

A useful index follows the filtering and ordering pattern. A composite index beginning with packet and then position can support this access pattern. PostgreSQL generally creates an index to implement a unique constraint on those same columns. Check existing indexes before adding a duplicate.

The query requests mapped rows. The earlier example selected only the title. Fetching whole objects is convenient when you need several fields. For a summary returning three numbers, a projection selecting those numbers can avoid loading long text and building unnecessary objects.

Another cost appears when a page of parent objects triggers a separate lazy query for every child collection. One initial query followed by ten child queries is the classic **N+1 problem**. Count the emitted statements. A suitable eager-loading strategy such as `selectinload` can fetch related rows in batches when a relationship is mapped. A dedicated aggregate query may fit a summary even better.

### 6 · Move the mapping to PostgreSQL

**Runs on your machine.** Use the Compose database from step one. The following program creates a small table in that practice database if necessary. It reads the table size and leaves existing rows untouched. Save it as `connection.py`. The migration in the next step uses a separate table.

``` python
import os

from dotenv import load_dotenv
from sqlalchemy import (
    URL,
    create_engine,
    func,
    select,
)
from sqlalchemy.orm import Session

from entries import Base, Entry


def address() -> URL:
    load_dotenv()
    return URL.create(
        "postgresql+psycopg",
        username="student",
        password=os.environ[
            "POSTGRES_PASSWORD"
        ],
        host="127.0.0.1",
        port=55432,
        database="reading",
    )


def main() -> None:
    engine = create_engine(address())
    try:
        Base.metadata.create_all(engine)
        with Session(engine) as session:
            query = select(
                func.count()
            ).select_from(Entry)
            print(session.scalar(query))
    finally:
        engine.dispose()


if __name__ == "__main__":
    main()
```

**Expected output** · A fresh practice database prints `0`. A database where you previously added entries prints its actual count. The earlier SQLite scripts stored their rows only in memory.

The URL names the PostgreSQL dialect and the Psycopg driver explicitly. Building a URL from fields avoids manually assembling a string containing a password. Keep the address construction separate from the act of connecting so other tools can use the same configuration.

For a web server, create the engine once per process and dispose of it during application shutdown. A session should normally belong to a request or a smaller unit of work. A synchronous session fits a synchronous worker. An asynchronous session also carries mutable state and should not be shared across simultaneous tasks.

The connection pool belongs to the engine. If four processes each allow five checked-out connections plus five overflow connections, the theoretical peak is forty. Compare that number with the database budget and leave capacity for migrations and operational tools. Increasing workers can move the bottleneck into the database.

### 7 · Give the schema a history

**Runs on your machine.** Alembic tracks revisions and applies transitions between them. Start from the Chapter 10 folder containing `connection.py`. Run `uv run alembic init migrations` once. Expect an `alembic.ini` file, an environment module and a versions directory. Keep the generated configuration and revision files under version control. Keep the dotenv file private.

For this practice project, replace the generated `migrations/env.py` with the following online migration environment. It uses the same URL function as the application. It intentionally runs against a connected database. The generated configuration normally includes the project directory on the Python import path.

``` python
from alembic import context
from sqlalchemy import create_engine

from connection import address


def run() -> None:
    engine = create_engine(address())
    try:
        with engine.connect() as conn:
            context.configure(
                connection=conn
            )
            with context.begin_transaction():
                context.run_migrations()
    finally:
        engine.dispose()


run()
```

**Expected result** · Running `uv run alembic current` connects to the database. A database without an applied revision has no current revision identifier to report. Alembic may also print diagnostic lines. This module is loaded by Alembic and expects that execution context.

Create a first revision with `uv run alembic revision --rev-id a001 -m create_review`. Find the generated Python file beginning with `a001` inside `migrations/versions`. Replace its contents with this complete revision.

``` python
from alembic import op
import sqlalchemy as sa

revision = "a001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "review",
        sa.Column(
            "id",
            sa.Integer,
            primary_key=True,
        ),
        sa.Column(
            "title",
            sa.String(100),
            nullable=False,
        ),
    )


def downgrade() -> None:
    op.drop_table("review")
```

Run `uv run alembic upgrade head`. **Expected result** · The practice database gains a review table. Running `uv run alembic current` now reports `a001`. The downgrade drops the table and its contents. Keep that consequence in mind before considering a reversal.

Run `uv run alembic revision --rev-id a002 -m add_state`. Replace the newly generated revision file with the following code. This time an existing review needs a value for the new field.

``` python
from alembic import op
import sqlalchemy as sa

revision = "a002"
down_revision = "a001"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column(
        "review",
        sa.Column(
            "state",
            sa.String(20),
            nullable=False,
            server_default="pending",
        ),
    )


def downgrade() -> None:
    op.drop_column("review", "state")
```

Run `uv run alembic upgrade head` again. **Expected result** · The current revision becomes `a002`. Existing reviews acquire the pending state. Future inserts that omit the field also receive the database default. The revision history connects `a002` to `a001` through `down_revision`.

A server default belongs to the database. A Python default inside an application applies only on paths that use that application behaviour. If a migration must make old rows valid, consider how those rows acquire a value before enforcing a non-null requirement.

On large tables you may choose a staged change. Add a nullable column, deploy code that writes it, fill existing rows in measured batches and verify the result. Tighten the constraint only when older writers and historical data are ready. The right sequence depends on the database, table size and availability requirements.

The example uses hand-written revisions. Alembic can also compare configured application metadata with a live schema to propose changes. That workflow requires supplying the target metadata to the migration environment. Review generated code carefully. A rename may appear as dropping one column and adding another, which can lose existing data.

A downgrade describes a reverse schema change. It does not necessarily reconstruct discarded business data. Removing the state column loses the state each reviewer chose. Before a real deployment, plan how to preserve data and how old application versions will behave during the transition.

## What goes wrong

### Everything works until a second request arrives

**Clue.** One failure leaves later requests reporting transaction errors. **Cause.** Several requests share a session that still holds failed state. **Repair.** Scope sessions to a unit of work and roll back on failure before reuse.

### The table exists but the new column is missing

**Clue.** A fresh test database passes while an older installation fails. **Cause.** The model changed without an applied migration. **Repair.** Compare the installed revision with the intended head. Test upgrading an existing database containing representative rows.

### An identifier appears even though the insert failed

**Clue.** The next successful row leaves a gap in a sequence. **Cause.** Identifiers can be allocated before a transaction commits. **Repair.** Verify business state with an actual query. Keep ordering or accounting rules separate from assumptions about gapless identifiers.

### Success disappears when the session closes

**Clue.** A row is visible inside the request and absent to a new connection. **Cause.** A flush issued SQL without completing the transaction. **Repair.** Give the service an explicit commit boundary and confirm the result from a new session.

### A database behaves differently under concurrent writers

**Clue.** Two requests both believe they created the only entry at position one. **Cause.** An application-level existence check ran before either insert became visible. **Repair.** Enforce the composite uniqueness rule in the database and translate the specific conflict for the losing caller.

## Interview corner

### 1 · When would you keep direct SQL?

Direct SQL works well for a small set of explicit queries or a database-specific operation. An ORM helps when you need object identity, change tracking and related records. Choose per workload and inspect the resulting SQL.

### 2 · What is the difference between flush and commit?

A flush sends pending changes into the current transaction. A commit completes it. A later failure can still roll back a successful flush.

### 3 · Why test a migration with old data?

An empty database cannot reveal how a new constraint treats existing nulls, duplicates or older representations. A realistic upgrade test checks both schema and preserved information.

## Shelf step

Shelf v0 stores Markdown books, their chapters and the sections within each chapter. It exposes the stored structure through a tested FastAPI service backed by PostgreSQL. You own the implementation. The following acceptance plan brings the previous chapters together without prescribing your repository’s code.

### Give the importer a precise input

Choose the Markdown subset you support and describe it in the README. A manageable first version can use one level-one title, level-two chapters and level-three sections. Decide how text before the first section is treated. State how you recognize fenced code so a heading-looking line inside a code example stays ordinary content.

Keep the original heading text for display. Assign stable book identity separately from that text. Record the chapter and section order explicitly. A section titled “Summary” can appear in every chapter. An import rule based on global title uniqueness would reject perfectly ordinary books.

Retain enough source information to explain a failure. A useful rejection identifies the book, the offending line and a reason. Avoid committing half a document while discovering whether its later headings make sense.

### Decide what a repeat import means

A first version can reject an existing book code with a conflict or replace the entire stored version deliberately. Document one policy and test it. A silent append that doubles every section on a repeated request is rarely what the reader intended.

For replacement, prepare a complete validated representation before taking database locks when the input fits your memory budget. Write the replacement inside a transaction. If a book can exceed that budget, use explicit limits or a staging design. Streaming alone cannot guarantee an atomic result.

Use foreign keys to prevent orphaned chapters and sections. Treat display positions as positive values if your public convention starts at one. Scope uniqueness to the parent. Decide whether deleting a parent should remove children or be rejected. An accidental cascade can destroy more data than the initiating operation suggests.

### Verify the reader’s experience

Begin with a tiny book containing two chapters. Give each chapter a section called “Summary.” Put a fenced code sample in the first section and include a line beginning with a heading marker inside it. A correct import under the proposed rules produces two chapters and two real sections.

Retrieve the first section by its documented address. Its code sample should retain its indentation and the apparent heading. List the chapters twice and verify their order. A fresh server process should see the same book after a restart.

Submit another book with a malformed final heading. The response should identify the line and leave no partial book behind. For a replacement policy, confirm the earlier complete version remains visible. Make that check through an independent session or a fresh HTTP request.

Run the migration history against an empty PostgreSQL database. Then run the service tests against that schema. A suite that builds tables only from ORM metadata can miss a broken revision. Keep one upgrade test that starts at a previous revision with existing data once the schema begins to change.

### Gate A

A finished first version can demonstrate a successful import, ordered reads, a rejected malformed document, a repeated import and persistence after restart. Its tests run from a documented command. A new reader can reproduce the schema using migration history. The project keeps its configuration separate from committed source.

The remaining gate belongs to your own work. Build Shelf v0 and complete the separate practice work before moving to the model internals in Book 2. At this point the service can tell you exactly which text it stored and where it came from. That is the evidence a later generated answer will need to cite.

## Recap

- Choose transaction boundaries around the promise made to the reader.
- Use parameters for values and constraints for durable invariants.
- Keep engines long-lived and sessions scoped to a unit of work.
- Test a failed write by reading the surviving state independently.
- Treat migrations and data preservation as part of the application.

## Workbook pointer

Exercises: Workbook 1, Chapter 10.
