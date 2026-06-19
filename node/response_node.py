import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)

def response_node(state):

    response = llm.invoke(
        state["messages"]
    )

    return {
        "messages": state["messages"] + [response]
    }