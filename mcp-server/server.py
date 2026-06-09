from fastmcp import FastMCP

from tools.pods import get_pods
from tools.nodes import get_nodes
from tools.deployments import get_deployments
from tools.logs import get_logs

mcp = FastMCP("DevOps MCP")

mcp.tool(get_pods)
mcp.tool(get_nodes)
mcp.tool(get_deployments)
mcp.tool(get_logs)

if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host="0.0.0.0",
        port=8001,
    )
