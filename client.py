# We need the langchain_mcp_adapters to connect with the mcp servers i.e
# to access the tools which are provided by the mcp servers
# We use the MultiServerMCPClient to connect to multiple MCP servers
from langchain_mcp_adapters.client import MultiServerMCPClient
# ReAct-style agent (replaces deprecated langgraph.prebuilt.create_react_agent)
from langchain.agents import create_agent
# We need the langchain_groq to connect with the groq server
# which is a large language model provider
from langchain_groq import ChatGroq

from dotenv import load_dotenv
load_dotenv()

#import asyncio is needed because MCP client and LangChain/LangGraph 
# operations are asynchronous, and asyncio.run() is used to execute them. 
import asyncio
import os

async def main():

    client = MultiServerMCPClient(
        {
            "math":
            {
                "command": "python",
                "args": ["mathserver.py"], #Ensure to give the correct file path
                "transport": "stdio",  # Medium of communication
            },
            "weather":
            {
                "command": "python",
                "args": ["weather.py"],
                "transport": "stdio",
            }
        }
    )

    os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

    # To get the tools which the mcp server provides
    tools = await client.get_tools()         
    # This will be the brain which will decide which tool to be used.
    # qwen-qwq-32b was retired; see https://console.groq.com/docs/deprecations
    model = ChatGroq(model="qwen/qwen3-32b")
    agent = create_agent(model, tools)
    # Getting the respons by passing the prompt
    math_response = await agent.ainvoke(
                {"messages": [{"role": "user", "content": "What's (3+5) * 12?"}]}
    ) 

    print("Math response:", math_response['messages'][-1].content)

    weather_response = await agent.ainvoke(
                 {"messages": [{"role": "user", "content": "What's the weather in california?"}]}
    ) 

    print("Weather response:", weather_response['messages'][-1].content)

asyncio.run(main())



