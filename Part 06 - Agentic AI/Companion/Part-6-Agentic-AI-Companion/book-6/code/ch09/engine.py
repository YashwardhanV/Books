import asyncio
from collections.abc import Awaitable, Callable
from dataclasses import dataclass, field
from typing import Literal

from analyst import Keep, Report, query, render
from pydantic import ValidationError


@dataclass(frozen=True)
class Call:
    name: str
    args: str


type Decision = Call | Literal["finish", "clarify"]
type Model = Callable[[tuple[str, ...]], Awaitable[Decision]]


@dataclass(frozen=True)
class Pending:
    label: str
    body: str
    until: float


@dataclass
class Run:
    owner: str
    status: str = "ready"
    history: list[str] = field(default_factory=list)
    trace: list[str] = field(default_factory=list)
    report: str = ""
    pending: Pending | None = None


@dataclass
class Memory:
    last: dict[str, str] = field(default_factory=dict)
    style: dict[str, str] = field(default_factory=dict)
    saved: dict[tuple[str, str], str] = field(default_factory=dict)

    def forget(self, owner: str) -> None:
        self.last.pop(owner, None)
        self.style.pop(owner, None)
        for key in list(self.saved):
            if key[0] == owner:
                del self.saved[key]


async def run(
    owner: str,
    question: str,
    model: Model,
    mem: Memory,
    steps: int = 5,
    seconds: float = 3.0,
) -> Run:
    s = Run(owner)
    s.history = [
        question,
        mem.style.get(owner, "default"),
        mem.last.get(owner, "no previous metric"),
    ]
    seen: set[Report] = set()
    loop = asyncio.get_running_loop()
    end = loop.time() + seconds
    s.status = "step_limit"
    try:
        async with asyncio.timeout_at(end):
            for i in range(1, steps + 1):
                if loop.time() >= end:
                    raise TimeoutError
                s.trace.append(f"{i} decide")
                action = await model(tuple(s.history))
                if loop.time() >= end:
                    raise TimeoutError
                if action == "clarify":
                    s.status = "clarify"
                    break
                if action == "finish":
                    s.status = "done" if s.report else "no_result"
                    break
                try:
                    if action.name == "report":
                        job = Report.model_validate_json(
                            action.args
                        )
                        if job in seen:
                            s.status = "repeat"
                            break
                        seen.add(job)
                        body = render(job, query(job))
                        if loop.time() >= end:
                            raise TimeoutError
                        s.report = body
                        mem.last[owner] = job.metric
                        s.history.append(body)
                        s.trace.append("read " + job.metric)
                    elif action.name == "keep" and s.report:
                        request = Keep.model_validate_json(
                            action.args
                        )
                        s.pending = Pending(
                            request.label,
                            s.report,
                            loop.time() + 60,
                        )
                        s.status = "waiting"
                        break
                    else:
                        s.status = "blocked"
                        break
                except ValidationError:
                    s.trace.append("invalid")
                    s.history.append(
                        "Invalid fields. Check schema."
                    )
    except TimeoutError:
        s.status = "timeout"
    s.trace.append(s.status)
    return s


def resume(
    s: Run, mem: Memory, actor: str, decision: str, now: float
) -> str:
    item = s.pending
    if s.status != "waiting" or not item:
        return "closed"
    if s.owner != actor:
        return "forbidden"
    s.pending = None
    if now >= item.until:
        s.status = "expired"
    elif decision != "yes":
        s.status = "declined"
    elif (actor, item.label) in mem.saved:
        s.status = "occupied"
    else:
        mem.saved[actor, item.label] = item.body
        s.status = "saved"
    s.trace.append(s.status)
    return s.status
