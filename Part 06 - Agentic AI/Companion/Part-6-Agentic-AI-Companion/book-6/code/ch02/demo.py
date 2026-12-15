import asyncio
from collections.abc import Awaitable, Callable
from dataclasses import dataclass, field

from pydantic import BaseModel, ConfigDict, Field


class Open(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    chapter: int = Field(ge=1, le=9)


@dataclass
class Run:
    observations: list[str] = field(default_factory=list)
    events: list[str] = field(default_factory=list)
    status: str = "running"
    answer: str = ""


type Model = Callable[[tuple[str, ...]], Awaitable[Open | str]]


async def fake_model(seen: tuple[str, ...]) -> Open | str:
    if seen:
        return f"Found {seen[-1]}"
    return Open(chapter=2)


async def lookup(request: Open) -> str:
    await asyncio.sleep(0)
    titles = {2: "The agent loop", 5: "Recovery"}
    return titles.get(request.chapter, "missing")


async def run(
    model: Model, steps: int = 3, seconds: float = 1.0
) -> Run:
    state = Run()
    loop = asyncio.get_running_loop()
    end = loop.time() + seconds
    try:
        async with asyncio.timeout_at(end):
            for turn in range(1, steps + 1):
                await asyncio.sleep(0)
                if loop.time() >= end:
                    raise TimeoutError
                state.events.append(f"{turn} decide")
                action = await model(tuple(state.observations))
                if loop.time() >= end:
                    raise TimeoutError
                if isinstance(action, str):
                    state.status = (
                        "done" if action.strip() else "empty"
                    )
                    state.answer = action
                    break
                state.events.append(f"{turn} open {action.chapter}")
                result = await lookup(action)
                if loop.time() >= end:
                    raise TimeoutError
                state.observations.append(result)
                state.events.append(f"{turn} observe {result}")
            else:
                state.status = "step_limit"
    except TimeoutError:
        state.status = "timeout"
    state.events.append(state.status)
    return state


async def main() -> None:
    complete = await run(fake_model)
    print(*complete.events, sep="\n")
    print(complete.answer)
    print((await run(fake_model, steps=1)).status)
    print((await run(fake_model, seconds=0)).status)


if __name__ == "__main__":
    asyncio.run(main())
