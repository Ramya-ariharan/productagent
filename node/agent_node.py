import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

from tools import (
    search_products,
    get_orders_details,
    get_user_details
)

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)

llm_with_tools = llm.bind_tools(
    [
        search_products,
        get_orders_details,
        get_user_details
    ]
)

def agent_node(state):

    response = llm_with_tools.invoke(
        state["messages"]
    )

    return {
        "messages": state["messages"] + [response]
    }