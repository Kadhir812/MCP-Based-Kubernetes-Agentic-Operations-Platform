from typing import TypedDict


class AgentState(TypedDict):
    question: str
    tool_result: str
    answer: str