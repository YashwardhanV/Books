import asyncio
import random
from collections.abc import Awaitable, Callable

import httpx

Call = Callable[[], Awaitable[httpx.Response]]


async def fetch(call: Call, budget: float) -> str:
    loop = asyncio.get_running_loop()
    end = loop.time() + budget
    async with asyncio.timeout_at(end):
        for n in range(3):
            wait = 0.0
            try:
                response = await call()
                response.raise_for_status()
                return response.text
            except httpx.HTTPStatusError as exc:
                r = exc.response
                if r.status_code not in {
                    429,
                    502,
                    503,
                    504,
                }:
                    raise
                delay = r.headers.get(
                    "Retry-After", "0"
                )
                if (
                    not delay.isascii()
                    or not delay.isdigit()
                ):
                    raise
                wait = float(delay)
            except (
                httpx.ConnectError,
                httpx.ReadTimeout,
            ):
                pass
            if n == 2:
                break
            wait += random.uniform(
                0, min(1, 0.1 * 2**n)
            )
            if loop.time() + wait >= end:
                raise TimeoutError(
                    "retry outside budget"
                )
            await asyncio.sleep(wait)
    raise RuntimeError("attempts exhausted")


async def main() -> None:
    codes = iter([503, 200])

    async def fake() -> httpx.Response:
        req = httpx.Request(
            "GET", "https://demo.invalid"
        )
        return httpx.Response(
            next(codes), request=req, text="OK"
        )

    print(await fetch(fake, 2))


if __name__ == "__main__":
    asyncio.run(main())
