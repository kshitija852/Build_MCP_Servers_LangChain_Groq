# The fastmcp is a standard framework for building mcp applications
from mcp.server.fastmcp import FastMCP 

mcp = FastMCP("Math")

#For each operation we need to define a tool
@mcp.tool()
def add(a: int, b: int) -> int:
    # This is a simple tool that adds two numbers
    return a + b

@mcp.tool()
def multiply(a: int, b: int) -> int:
    # This is a simple tool that multiplies two numbers
    return a * b

# The transport = stdio tells the server to:
# Use the standard input and outptut(stdin and stdout) to receive and 
# respond to tool function calls

if __name__ == "__main__":
    mcp.run(transport="stdio")