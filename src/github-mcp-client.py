import asyncio
import os
import pprint
import sys

import httpx
from mcp.client.session import ClientSession
from mcp.client.streamable_http import streamable_http_client

SERVER_URL = "https://api.githubcopilot.com/mcp/"
TOKEN_ENV_VAR = "CODEX_GITHUB_PERSONAL_ACCESS_TOKEN"


def _extract_streams(obj):
    """
    streamable_http_client(...) may yield:
      - a single object with .read_stream/.write_stream
      - a 2-tuple (read_stream, write_stream)
      - a 3-tuple (read_stream, write_stream, extra)
    This helper normalizes all of them to (read_stream, write_stream).
    """

    if isinstance(obj, (tuple, list)):
        if len(obj) < 2:
            raise ValueError(f"Expected at least 2 items, got {len(obj)}: {obj!r}")
        return obj[0], obj[1]

    if hasattr(obj, "read_stream") and hasattr(obj, "write_stream"):
        return obj.read_stream, obj.write_stream

    raise TypeError(
        f"Don't know how to extract streams from: {type(obj)}. "
        f"Has attrs: {dir(obj)[:30]} ..."
    )


def _require_token():
    token = os.getenv(TOKEN_ENV_VAR)
    if not token:
        print(
            f"Missing {TOKEN_ENV_VAR}. Set it to your GitHub PAT before running.",
            file=sys.stderr,
        )
        sys.exit(1)
    return token


def _pluck_list(result, key):
    if result is None:
        return []
    if isinstance(result, dict):
        return result.get(key, [])
    if hasattr(result, key):
        return getattr(result, key)
    return []


def _print_named_list(title, items):
    print(f"\n{title} ({len(items)})")
    for item in items:
        if isinstance(item, dict):
            name = item.get("name") or item.get("uri") or str(item)
            desc = item.get("description")
        else:
            name = (
                getattr(item, "name", None) or getattr(item, "uri", None) or str(item)
            )
            desc = getattr(item, "description", None)
        if desc:
            print(f"- {name}: {desc}")
        else:
            print(f"- {name}")


async def main():
    token = _require_token()
    headers = {"Authorization": f"Bearer {token}"}

    async with httpx.AsyncClient(headers=headers) as http_client:
        async with streamable_http_client(
            SERVER_URL, http_client=http_client
        ) as transport:
            read_stream, write_stream = _extract_streams(transport)

            async with ClientSession(read_stream, write_stream) as session:
                initialize_result = await session.initialize()
                print("\nInitialize result:")
                pprint.pprint(initialize_result)

                tools_result = await session.list_tools()
                resources_result = await session.list_resources()
                prompts_result = await session.list_prompts()

                tools = _pluck_list(tools_result, "tools")
                resources = _pluck_list(resources_result, "resources")
                prompts = _pluck_list(prompts_result, "prompts")

                print("Server features:")
                print(f"- tools: {len(tools)}")
                print(f"- resources: {len(resources)}")
                print(f"- prompts: {len(prompts)}")

                _print_named_list("Tools", tools)
                _print_named_list("Resources", resources)
                _print_named_list("Prompts", prompts)

                print("\nAll tool methods:")
                for tool in tools:
                    if isinstance(tool, dict):
                        name = tool.get("name", str(tool))
                    else:
                        name = getattr(tool, "name", str(tool))
                    print(f"- {name}")


if __name__ == "__main__":
    asyncio.run(main())
