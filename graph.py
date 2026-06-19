import os

from dotenv import load_dotenv

from langchain_groq import ChatGroq

from langchain_core.messages import HumanMessage

from node.agent_node import agent_node
from node.tool_node import tool_node
from node.response_node import response_node
from langgraph.graph import StateGraph, END
from state import AgentState

graph = StateGraph(AgentState)

from router import router


load_dotenv()


#nodes
graph.add_node("agent", agent_node)
graph.add_node("tools", tool_node)
graph.add_node("response", response_node)

#entry point
graph.set_entry_point("agent")

#entry point
graph.add_conditional_edges(
    "agent",
    router
)

graph.add_edge(
    "tools",
    "response"
)

graph.add_edge(
    "response",
    END
)


app = graph.compile()

