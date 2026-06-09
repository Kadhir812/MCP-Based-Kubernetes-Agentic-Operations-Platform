import asyncio
import os

from fastmcp import Client


async def main():
    mcp_url = os.getenv("MCP_URL", "http://localhost:8001/mcp")

    async with Client(mcp_url) as client:
#         result = await client.call_tool(
#     "get_logs",
#     {
#         "namespace": "default",
#         "pod_name": "backend-5894b46958-lbrmz"
#     }
# )
    
        result = await client.call_tool("get_pods")
        print(result)


asyncio.run(main())


# kubectl port-forward svc/mcp-service 8001:8001
# and python test_client.py