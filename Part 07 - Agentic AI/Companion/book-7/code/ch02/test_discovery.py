import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def exercise() -> None:
    path = Path(__file__).with_name("catalogue.py")
    options = StdioServerParameters(
        command=sys.executable, args=[str(path)]
    )
    async with (
        asyncio.timeout(20),
        stdio_client(options) as streams,
    ):
        async with ClientSession(*streams) as session:
            hello = await session.initialize()
            assert hello.protocolVersion == "2025-11-25"
            assert hello.capabilities.resources is not None
            assert hello.capabilities.prompts is not None
            resources = await session.list_resources()
            assert (
                str(resources.resources[0].uri) == "book://notes/c7"
            )
            prompt = await session.get_prompt("explain")
            assert "cite its URI" in prompt.messages[0].content.text
            for query in [" ", "x" * 61]:
                result = await session.call_tool(
                    "find_note", {"query": query}
                )
                assert result.isError


def test_discovery() -> None:
    asyncio.run(exercise())
