from langgraph.graph import END

def router(state):

    print("\n===== ROUTER =====")

    last_message = state["messages"][-1]

    print("Last Message:")
    print(last_message)

    if last_message.tool_calls:

        print("Tool Call Found")

        return "tools"

    print("No Tool Call")

    return END