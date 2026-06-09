import asyncio

from langchain_core.messages import HumanMessage, ToolMessage

from agent import llm_with_tools, tools


async def main():

    user_query = "Show all deployments"

    # Step 1: LLM decides tool
    response = llm_with_tools.invoke(user_query)

    print("\n=== TOOL SELECTION ===\n")
    print(response.tool_calls)

    messages = [
        HumanMessage(content=user_query),
        response
    ]

    # Step 2: Execute selected tool
    for tool_call in response.tool_calls:

        tool_name = tool_call["name"]

        result = await tools[
            tool_name
        ].ainvoke(tool_call["args"])

        print("\n=== TOOL RESULT ===\n")
        print(result)

        messages.append(
            ToolMessage(
                content=str(result),
                tool_call_id=tool_call["id"]
            )
        )

    # Step 3: Ask LLM to generate final answer
    final_response = llm_with_tools.invoke(messages)

    print("\n=== FINAL ANSWER ===\n")
    print(final_response.content)


asyncio.run(main())
# manual orchestration