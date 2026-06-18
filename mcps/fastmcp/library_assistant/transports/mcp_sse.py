from fastmcp import FastMCP
# not recommended in modern system
# wont work for new versions
mcp = FastMCP("My MCP Server")

@mcp.tool
def add(a: int, b: int) -> int:
    return a + b

if __name__ == "__main__":
    mcp.run(
        transport="sse",
        host="0.0.0.0",
        port=1000,
        path="/"
    )