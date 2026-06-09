from mcp_client import call_mcp_tool
from groq_service import ask_groq


async def route_prompt(prompt: str):

    prompt = prompt.lower()

    if "pods" in prompt:
        return await call_mcp_tool("get_pods")

    elif "nodes" in prompt:
        return await call_mcp_tool("get_nodes")

    elif "deployments" in prompt:
        return await call_mcp_tool("get_deployments")

    else:
        return ask_groq(prompt)