import asyncio
import json
from collections.abc import AsyncIterator
from time import monotonic

from auth import api_key, issue, principal
from fastapi import (
    BackgroundTasks,
    FastAPI,
    Header,
    HTTPException,
)
from fastapi.responses import StreamingResponse
from fastapi.testclient import TestClient
from jwt import InvalidTokenError
from pydantic import BaseModel, Field

app = FastAPI()
last: dict[str, float] = {}
finished: list[str] = []


class Query(BaseModel):
    question: str = Field(
        min_length=1, max_length=200
    )


def frame(event: str, text: str) -> str:
    return f"event: {event}\ndata: {json.dumps(text)}\n\n"


async def fake(q: str) -> AsyncIterator[str]:
    if q == "slow":
        await asyncio.sleep(1)
    yield "14 "
    yield "days"


async def stream(q: str) -> AsyncIterator[str]:
    try:
        async with asyncio.timeout(0.2):
            async for part in fake(q):
                yield frame("delta", part)
            yield frame("cite", "a2")
        yield frame("done", "ok")
    except TimeoutError:
        yield frame("error", "timeout")


@app.post("/read")
async def read(
    query: Query,
    tasks: BackgroundTasks,
    authorization: str = Header(""),
) -> StreamingResponse:
    try:
        user = principal(authorization)
    except (ValueError, InvalidTokenError) as exc:
        raise HTTPException(401) from exc
    now = monotonic()
    if now - last.get(user, -100.0) < 60:
        raise HTTPException(
            429, headers={"Retry-After": "60"}
        )
    last[user] = now
    tasks.add_task(finished.append, "closed")
    return StreamingResponse(
        stream(query.question),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-store"},
    )


if __name__ == "__main__":
    with TestClient(app) as client:
        for token in (
            "",
            "Key " + api_key,
            "Bearer " + issue(),
        ):
            r = client.post(
                "/read",
                json={"question": "Loan?"},
                headers={"Authorization": token},
            )
            print(
                r.status_code, r.text.count("event:")
            )
        print(finished)
