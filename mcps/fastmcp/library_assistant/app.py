from fastmcp import FastMCP

from prompts.books import register_prompts
from tools.books import register_tools
from resources.books import register_resources


def create_server() -> FastMCP:
    mcp = FastMCP(
        name="Books Storage MCP",
        version="1.0.0"
    )

    # Register all MCP components
    register_prompts(mcp)
    register_tools(mcp)
    register_resources(mcp)

    return mcp

if __name__ == "__main__":
    mcp = create_server()
    mcp.run()