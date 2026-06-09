from typing import TypedDict
import asyncio

from langgraph.graph import (
    StateGraph,
    START,
    END
)

from agent import (
    llm_with_tools,
    tools
)


class AgentState(TypedDict):
    question: str
    llm_response: object
    tool_result: object


# --------------------------
# Agent Node
# --------------------------
def agent_node(state: AgentState):

    response = llm_with_tools.invoke(
        state["question"]
    )

    return {
        "llm_response": response
    }


# --------------------------
# Tool Node
# --------------------------
def tool_node(state: AgentState):

    tool_call = state[
        "llm_response"
    ].tool_calls[0]

    tool_name = tool_call["name"]

    result = asyncio.run(
        tools[
            tool_name
        ].ainvoke(
            tool_call["args"]
        )
    )

    return {
        "tool_result": result
    }


# --------------------------
# Build Graph
# --------------------------
workflow = StateGraph(
    AgentState
)

workflow.add_node(
    "agent",
    agent_node
)

workflow.add_node(
    "tool",
    tool_node
)

workflow.add_edge(
    START,
    "agent"
)

workflow.add_edge(
    "agent",
    "tool"
)

workflow.add_edge(
    "tool",
    END
)

graph = workflow.compile()


# --------------------------
# Test
# --------------------------
if __name__ == "__main__":

    result = graph.invoke(
        {
            "question": "Show all deployments"
        }
    )

    print("\n===== GRAPH RESULT =====\n")
    print(result)

    print("\n===== TOOL RESULT =====\n")
    print(result["tool_result"])