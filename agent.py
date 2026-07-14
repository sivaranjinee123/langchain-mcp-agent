import os
import asyncio

from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent

from langchain_mcp_adapters.client import MultiServerMCPClient


load_dotenv()


async def main():

    model = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=os.getenv("GOOGLE_API_KEY"),
    )

    client = MultiServerMCPClient(
        {
            "math": {
                "command": "python",
                "args": ["mcp_math_server.py"],
                "transport": "stdio",
            }
        }
    )

    tools = await client.get_tools()

    agent = create_agent(
        model=model,
        tools=tools,
    )

    response = await agent.ainvoke(
        {
            "messages": [
                (
                    "user",
                    "What is 5 multiplied by 50 and then divided by 9?"
                )
            ]
        }
    )

    answer = response["messages"][-1].content

    print(answer[0]["text"])


if __name__ == "__main__":
    asyncio.run(main())