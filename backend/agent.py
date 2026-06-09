import os

from dotenv import load_dotenv
from langchain.tools import tool
from langchain_groq import ChatGroq

from mcp_client import call_mcp_tool

load_dotenv()


@tool
async def get_pods_tool():
    """Get all Kubernetes pods"""
    return await call_mcp_tool("get_pods")


@tool
async def get_nodes_tool():
    """Get all Kubernetes nodes"""
    return await call_mcp_tool("get_nodes")


@tool
async def get_deployments_tool():
    """Get all Kubernetes deployments"""
    return await call_mcp_tool("get_deployments")


llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)

tools = {
    "get_pods_tool": get_pods_tool,
    "get_nodes_tool": get_nodes_tool,
    "get_deployments_tool": get_deployments_tool,
}

llm_with_tools = llm.bind_tools(
    list(tools.values())
)