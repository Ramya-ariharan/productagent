import os

from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage

from graph import app

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)

query = input("Enter Query: ")

result = app.invoke(
    {
        "messages": [
            HumanMessage(content=query)
        ],
        "llm": llm
    }
)

print("\n===== FINAL RESPONSE =====\n")
print(result["messages"][-1].content)