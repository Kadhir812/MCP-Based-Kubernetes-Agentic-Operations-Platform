from typing import TypedDict

from langgraph.graph import (
    StateGraph,
    START,
    END,
)

from agent import llm_with_tools


class AgentState(TypedDict):
    question: str
    llm_response: object


def agent_node(state: AgentState):

    response = llm_with_tools.invoke(
        state["question"]
    )

    return {
        "llm_response": response
    }


workflow = StateGraph(AgentState)

workflow.add_node(
    "agent",
    agent_node
)

workflow.add_edge(
    START,
    "agent"
)

workflow.add_edge(
    "agent",
    END
)

graph = workflow.compile()


if __name__ == "__main__":

    result = graph.invoke(
        {
            "question": "Show all deployments"
        }
    )

    print("\n===== GRAPH RESULT =====\n")
    print(result)

    print("\n===== LLM RESPONSE =====\n")
    print(result["llm_response"])

    print("\n===== TOOL CALLS =====\n")
    print(
        result["llm_response"].tool_calls
    )