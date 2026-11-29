"""Launch the same local stdio server and verify its tool without Claude Code."""

import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def smoke_test() -> None:
    server = Path(__file__).with_name("ticket_mcp.py")
    params = StdioServerParameters(command=sys.executable, args=[str(server)])
    async with stdio_client(params) as (reader, writer):
        async with ClientSession(reader, writer) as session:
            await session.initialize()
            tools = await session.list_tools()
            assert [tool.name for tool in tools.tools] == ["get_ticket"]
            found = await session.call_tool("get_ticket", {"ticket_id": "T-01"})
            assert not found.isError and found.content[0].text == "Muốn hoàn phí"
            missing = await session.call_tool("get_ticket", {"ticket_id": "T-99"})
            assert missing.isError and "ticket_not_found" in missing.content[0].text
    print("MCP: get_ticket, T-01 found, T-99 handled")


if __name__ == "__main__":
    asyncio.run(smoke_test())
