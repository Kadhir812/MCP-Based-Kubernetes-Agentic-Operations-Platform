import asyncio

from agent import (
    llm_with_tools,
    tools
)


async def main():

    response = llm_with_tools.invoke(
        "Show all deployments"
    )

    print("\nSelected Tool:")
    print(response.tool_calls)

    for tool_call in response.tool_calls:

        tool_name = tool_call["name"]

        result = await tools[
            tool_name
        ].ainvoke({})

        print("\nResult:")
        print(result)


asyncio.run(main())