import asyncio
import sys
from pathlib import Path

from catalogue import KEY, Hit
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from pydantic import AnyUrl


class FakeModel:
    def term(self) -> str:
        return "checkpoint"


async def read(term: str) -> str:
    path = Path(__file__).with_name("catalogue.py")
    config = StdioServerParameters(
        command=sys.executable, args=[str(path)]
    )
    async with stdio_client(config) as streams:
        async with ClientSession(*streams) as session:
            await session.initialize()
            listing = await session.list_tools()
            if "find_note" not in {t.name for t in listing.tools}:
                raise RuntimeError("Missing tool")
            result = await session.call_tool(
                "find_note", {"query": term}
            )
            if result.isError:
                return "no usable result"
            hit = Hit.model_validate(result.structuredContent)
            if hit.uri != KEY:
                raise ValueError("Unexpected book")
            page = await session.read_resource(AnyUrl(KEY))
            body = getattr(page.contents[0], "text", "")
            if not hit.quote or hit.quote not in body:
                raise ValueError("Unverified quote")
            return f"{hit.quote} [{hit.uri}]"


async def main() -> None:
    async with asyncio.timeout(20):
        print(await read(FakeModel().term()))


if __name__ == "__main__":
    asyncio.run(main())
