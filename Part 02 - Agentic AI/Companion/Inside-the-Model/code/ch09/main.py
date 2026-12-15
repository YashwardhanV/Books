import os
import time
from collections.abc import Callable
from pathlib import Path
from typing import Literal
from urllib.request import Request, urlopen

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    ValidationError,
)

type Label = Literal["memory", "scheduling", "storage"]
type Client = Callable[[str], str]


class Answer(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    topic: Label


class Message(BaseModel):
    role: str
    content: str


class Body(BaseModel):
    model: str
    messages: list[Message]
    temperature: float = 0
    max_tokens: int = 64


class Choice(BaseModel):
    message: Message


class Reply(BaseModel):
    choices: list[Choice] = Field(min_length=1)


def local(question: str) -> str:
    model = os.environ["LOCAL_MODEL"]
    prompt = (
        'Return only {"topic":"memory"}. Replace memory '
        "with scheduling or storage when appropriate.\n"
        + question
    )
    body = Body(
        model=model,
        messages=[Message(role="user", content=prompt)],
    )
    port = int(os.getenv("LOCAL_PORT", "11434"))
    req = Request(
        f"http://127.0.0.1:{port}/v1/chat/completions",
        data=body.model_dump_json().encode(),
        headers={"Content-Type": "application/json"},
    )
    with urlopen(req, timeout=60) as response:
        reply = Reply.model_validate_json(response.read())
    return reply.choices[0].message.content


cases: list[tuple[str, Label]] = [
    ("A virtual page needs a frame.", "memory"),
    ("Which thread runs next?", "scheduling"),
    ("Flush a file to disk.", "storage"),
    ("The TLB missed.", "memory"),
    ("A task used its time slice.", "scheduling"),
    ("A disk sector was remapped.", "storage"),
]


def score(client: Client) -> tuple[int, int, int, int]:
    ok = wrong = invalid = failed = 0
    for question, gold in cases:
        try:
            raw = client(question)
        except (OSError, ValidationError):
            failed += 1
            continue
        try:
            pred = Answer.model_validate_json(raw).topic
        except ValidationError:
            invalid += 1
            continue
        if pred == gold:
            ok += 1
        else:
            wrong += 1
    return ok, wrong, invalid, failed


def demo() -> tuple[int, int, int, int]:
    replies = iter(
        [
            '{"topic":"memory"}',
            '{"topic":"scheduling"}',
            '{"topic":"storage"}',
            '{"topic":"storage"}',
            "scheduling",
            '{"topic":"storage"}',
        ]
    )
    return score(lambda _: next(replies))


if __name__ == "__main__":
    env = Path(".env")
    if env.exists():
        from dotenv import load_dotenv

        load_dotenv(env)
    if os.getenv("LOCAL_MODEL"):

        def timed(q: str) -> str:
            t = time.perf_counter()
            try:
                return local(q)
            finally:
                elapsed = time.perf_counter() - t
                print(f"{elapsed:.3f} s", q)

        start = time.perf_counter()
        print(score(timed))
        print(round(time.perf_counter() - start, 2), "seconds")
    else:
        print("fixture", demo())
