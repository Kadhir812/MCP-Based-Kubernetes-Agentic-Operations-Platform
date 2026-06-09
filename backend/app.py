from fastapi import FastAPI
import os
import requests

from mcp_client import call_mcp_tool
from graph_agent import run_agent



app = FastAPI()


@app.get("/test-mcp")
def test_mcp():

    mcp_url = os.getenv("MCP_URL", "http://mcp-service:8001/mcp")

    response = requests.post(
        mcp_url,
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
        },
        json={
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2024-11-05",
                "capabilities": {},
                "clientInfo": {
                    "name": "backend-test",
                    "version": "0.1.0",
                },
            },
        },
        timeout=10,
    )

    return {
        "status": response.status_code,
        "body": response.text
    }
    
@app.get("/chat")
def chat(prompt: str):

    answer = run_agent(prompt)

    return {
        "response": answer
    }


@app.get("/pods")
async def pods():
    return await call_mcp_tool("get_pods")


@app.get("/nodes")
async def nodes():
    return await call_mcp_tool("get_nodes")


@app.get("/deployments")
async def deployments():
    return await call_mcp_tool("get_deployments")


@app.get("/logs")
async def logs(
    namespace: str,
    pod_name: str
):
    return await call_mcp_tool(
        "get_logs",
        {
            "namespace": namespace,
            "pod_name": pod_name
        }
    )