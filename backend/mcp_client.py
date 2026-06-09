import os
import json

from fastmcp import Client


async def call_mcp_tool(
    tool_name: str,
    arguments: dict | None = None
):
    mcp_url = os.getenv(
        "MCP_URL",
        "http://mcp-service:8001/mcp"
    )

    async with Client(mcp_url) as client:

        result = await client.call_tool(
            tool_name,
            arguments or {}
        )

        if result.content:
            return json.loads(
                result.content[0].text
            )

        return None