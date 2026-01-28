import asyncio

from mcp.client.session import ClientSession
from mcp.client.streamable_http import streamable_http_client

SERVER_URL = "http://localhost:8080/mcp"


def _extract_streams(obj):
    """
    streamable_http_client(...) may yield:
      - a single object with .read_stream/.write_stream
      - a 2-tuple (read_stream, write_stream)
      - a 3-tuple (read_stream, write_stream, extra)
    This helper normalizes all of them to (read_stream, write_stream).
    """

    print(f"obj:{len(obj)}\n")

    # Case 1: tuple-like
    if isinstance(obj, tuple) or isinstance(obj, list):
        if len(obj) < 2:
            raise ValueError(f"Expected at least 2 items, got {len(obj)}: {obj!r}")
        return obj[0], obj[1]

    # Case 2: attribute-based
    if hasattr(obj, "read_stream") and hasattr(obj, "write_stream"):
        return obj.read_stream, obj.write_stream

    # Fallback: show what we got
    raise TypeError(
        f"Don't know how to extract streams from: {type(obj)}. "
        f"Has attrs: {dir(obj)[:30]} ..."
    )


async def main():
    async with streamable_http_client(SERVER_URL) as transport:
        read_stream, write_stream = _extract_streams(transport)

        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()

            print("\n--- TOOL CALL ---")
            add_result = await session.call_tool("add", {"a": 2, "b": 3})
            print("add(2, 3) =", add_result)

            print("\n--- RESOURCE READ ---")
            greeting = await session.read_resource("greeting://Jeff")
            print("greeting://Jeff =", greeting)

            print("\n--- PROMPT GET ---")
            prompt = await session.get_prompt(
                "greet_user", {"name": "Jeff", "style": "formal"}
            )
            print("prompt =", prompt)


if __name__ == "__main__":
    asyncio.run(main())
