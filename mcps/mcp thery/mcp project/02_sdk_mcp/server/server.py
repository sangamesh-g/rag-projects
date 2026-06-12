from mcp.server import Server
from mcp.server.stdio import stdio_server

server = Server(
    name="notes-server",
    version="1.0.0"
)
# print("server directory:",dir(server))
# In Raw MCP, your startup looked like:
# transport = StdioTransport()
# dispatcher = MCPDispatcher()
'''
creates a server object that already contains:

    Protocol handling
    Request routing
    Session management
    Capability handling
    Tool dispatch infrastructure
    Resource dispatch infrastructure

Notice:

No transport object
No dispatcher object
No registry object
'''

from mcp import types

@server.list_tools()
async def list_tools():
    return [
        types.Tool(
            name="create_note",
            description="Create a new note with a title and content.",
            inputSchema={
                "type": "object",
                "properties": {
                    "title": {"type": "string"},
                    "content": {"type": "string"}
                },
                "required": ["title", "content"]
            }
        ),
        types.Tool(
            name="get_note",
            description="Get note by id",
            inputSchema={
                "type": "object",
                "properties": {
                    "note_id": {"type": "string"}
                },
                "required": ["note_id"]
            }
        )
    ]