from agent import llm_with_tools


response = llm_with_tools.invoke(
    "Show all deployments"
)

print("\n===== RESPONSE =====\n")
print(response)

print("\n===== CONTENT =====\n")
print(response.content)

print("\n===== TOOL CALLS =====\n")
print(response.tool_calls)