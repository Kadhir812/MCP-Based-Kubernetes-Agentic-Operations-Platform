from typing import TypedDict
import asyncio

from langgraph.graph import (
    StateGraph,
    START,
    END
)

from agent import (
    llm,
    llm_with_tools,
    tools
)


class AgentState(TypedDict):
    question: str
    llm_response: object
    tool_result: object
    final_answer: str


# -----------------------------------
# Agent Node
# -----------------------------------
def agent_node(state: AgentState):

    response = llm_with_tools.invoke(
        state["question"]
    )

    return {
        "llm_response": response
    }


# -----------------------------------
# Tool Node
# -----------------------------------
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


# -----------------------------------
# Summary Node
# -----------------------------------
def summary_node(state: AgentState):

    prompt = f"""
You are a Kubernetes operations assistant.

User Question:
{state["question"]}

Tool Result:
{state["tool_result"]}

Provide a concise and useful response.
"""

    response = llm.invoke(prompt)

    return {
        "final_answer": response.content
    }


# -----------------------------------
# Build Graph
# -----------------------------------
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

workflow.add_node(
    "summary",
    summary_node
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
    "summary"
)

workflow.add_edge(
    "summary",
    END
)

graph = workflow.compile()


def run_agent(question: str):

    result = graph.invoke(
        {
            "question": question
        }
    )

    return result["final_answer"]


# -----------------------------------
# Test
# -----------------------------------
if __name__ == "__main__":

    result = run_agent("Show all deployments")

    print("\n===== FINAL ANSWER =====\n")
    print(result)