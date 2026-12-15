import asyncio
import json
import os
from collections.abc import AsyncIterator
from time import perf_counter

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import (
    HTMLResponse,
    StreamingResponse,
)
from openai import AsyncOpenAI, OpenAIError

load_dotenv()
app = FastAPI()
page = """
<pre id="out"></pre><button id="stop">Stop</button>
<script>
const out = document.querySelector('#out');
const s = new EventSource('/demo');
s.onmessage = e => {
  out.textContent += JSON.parse(e.data);
};
s.addEventListener('done', () => s.close());
s.onerror = () => {
  s.close();
  out.textContent += ' [lost]';
};
const stopBtn = document.querySelector('#stop');
stopBtn.onclick = () => s.close();
</script>
"""


@app.get("/")
def home() -> HTMLResponse:
    return HTMLResponse(page)


async def feed(
    client: AsyncOpenAI, model: str
) -> AsyncIterator[str]:
    start = perf_counter()
    first = True
    ok = False
    try:
        async with asyncio.timeout(45):
            stream = (
                await client.chat.completions.create(
                    model=model,
                    messages=[
                        {
                            "role": "user",
                            "content": "Say Ready",
                        }
                    ],
                    stream=True,
                )
            )
            async with stream:
                async for part in stream:
                    for item in part.choices:
                        if text := item.delta.content:
                            if first:
                                print(
                                    "TTFT",
                                    perf_counter()
                                    - start,
                                )
                                first = False
                            data = json.dumps(text)
                            yield f"data: {data}\n\n"
                        if (
                            item.finish_reason
                            is not None
                        ):
                            ok = (
                                item.finish_reason
                                == "stop"
                            )
    except (OpenAIError, TimeoutError, ValueError):
        ok = False
    if ok and not first:
        yield "event: done\ndata: {}\n\n"


async def local() -> AsyncIterator[str]:
    async with AsyncOpenAI(
        api_key="local",
        base_url="http://127.0.0.1:11434/v1/",
        max_retries=0,
    ) as client:
        async for event in feed(
            client, os.environ["MODEL"]
        ):
            yield event


@app.get("/demo")
def demo() -> StreamingResponse:
    return StreamingResponse(
        local(), media_type="text/event-stream"
    )
