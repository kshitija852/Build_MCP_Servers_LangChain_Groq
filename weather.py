import os
import sys

from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP

load_dotenv()

_weather_port = int(os.environ.get("MCP_WEATHER_PORT", "8000"))
mcp = FastMCP("Weather", port=_weather_port)

@mcp.tool()
async def get_weather(location: str) -> str:
    # This is a simple tool that gets the weather for a given location
    return "It is always sunny in California"

if __name__ == "__main__":
    # Interactive `python weather.py`: stdin is a TTY — stdio would treat typing/Enter as
    # invalid JSON-RPC (EOF / parse errors). Serve HTTP instead for manual runs.
    # `MultiServerMCPClient` spawns this with a pipe stdin → not a TTY → stdio.
    if sys.stdin.isatty():
        print(
            f"Weather MCP (streamable-http): http://127.0.0.1:{_weather_port}/mcp",
            flush=True,
        )
        mcp.run(transport="streamable-http")
    else:
        mcp.run(transport="stdio")
