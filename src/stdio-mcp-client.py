import asyncio
from pathlib import Path
import sys

from mcp import ClientSession
from mcp.client.stdio import StdioServerParameters, stdio_client


async def main():
    # Path to your MCP server script
    server_path = Path(__file__).parent / "stdio-mcp-server.py"

    # Use the current Python interpreter (usually best inside a venv)
    server = StdioServerParameters(
        command=sys.executable,
        args=[str(server_path)],
        # env can be provided if you need, e.g. {"PYTHONUNBUFFERED": "1"}
    )

    # Spawn the server as a subprocess and communicate over stdio
    async with stdio_client(server) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            # 1) MCP handshake
            await session.initialize()

            # 2) Discover tools exposed by the server
            tools = await session.list_tools()
            print("\n=== tools/list ===")
            for t in tools.tools:
                print(f"- {t.name}: {t.description}")

            # 3) Call the tool
            print("\n=== tools/call: search_flights ===")
            result = await session.call_tool(
                "search_flights",
                {
                    "origin": "YVR",
                    "destination": "SFO",
                    "depart_date": "2026-02-10",
                    "cabin": "economy",
                    "max_results": 3,
                },
            )

            # MCP tool results are returned as "content" items (often text or JSON-like)
            # Depending on server/client versions, you may see different content item types.
            print(result)

            # If you want to pretty-print JSON-like outputs, many servers return text content.
            # Example: if result.content[0].text exists, you can print it:
            if getattr(result, "content", None):
                for i, item in enumerate(result.content):
                    text = getattr(item, "text", None)
                    if text is not None:
                        print(f"\n--- content[{i}] ---\n{text}")


if __name__ == "__main__":
    asyncio.run(main())
