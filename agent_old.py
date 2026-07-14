import os
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.tools import tool
from langchain.agents import create_agent

load_dotenv()


model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
)

@tool
def add(a:float,b:float) -> float:
    """Multiply two numbers."""
    return a+b

@tool
def multiply(a:float,b:float) -> float:
    """Multiply two numbers."""
    return a*b

@tool 
def divide(a:float,b:float) -> float:
    """Divide two numbers"""
    if b==0:
        return "Cannot divide by zero"
    return a/b


agent=create_agent(
    model=model,
    tools=[add,multiply,divide],
)

response=agent.invoke(
    {
        "messages":[
            (
                "user",
                "what is 20 multiplied by 4 and then divided by 5?"
            )
        ]
    }
)

answer = response["messages"][-1].content

print(answer[0]["text"])