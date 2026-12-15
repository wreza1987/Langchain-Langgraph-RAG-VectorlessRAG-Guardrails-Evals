from langchain_mcp_adapters.client import MultiServerMCPClient
# from langgraph.prebuilt import create_react_agent ## deprecated
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI

import os, sys
from dotenv import load_dotenv
load_dotenv()

import asyncio

async def main():
    client = MultiServerMCPClient(
        {
            "math": {
                "command": sys.executable,
                "args": [
                    r"E:\Projects\LLM\Complete Agentic AI Course In 10 Hours- Langchain, Langgraph, RAG,Vectorl\Code\203 MCP\mathserver.py"
                ],
                "transport": "stdio",
            },
            "weather": {
                "url": "http://localhost:8000/mcp",
                "transport": "streamable_http",
            }
        }
    )

    
    os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

    tools = await client.get_tools()
    model = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite"
    )
    agent = create_agent(model=model, tools=tools)

    math_response = await agent.ainvoke(
        {"messages": [{"role": "user", "content": "what's (3+5) x 12?"}]}
    )

    print(f"Math response: {math_response['messages'][-1].content}")

    weather_response = await agent.ainvoke(
        {"messages": [{"role": "user", "content": "what's the weather like in London?"}]}
    )

    print(f"Weather response: {weather_response['messages'][-1].content}")

asyncio.run(main())
