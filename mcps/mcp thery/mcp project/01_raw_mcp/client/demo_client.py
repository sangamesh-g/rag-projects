from client import MCPClient

client = MCPClient(
    "D:\\RAG applications\\mcps\\mcp thery\\mcp project\\01_raw_mcp\\server\\server.py"
)

print(
    "Initializing client...",
    client.initialize()
)
print(
    "Listing tools...",
    client.list_tools()
)
print(
    "Calling tool...",
    client.call_tool(
        "create_note",
        {
            "title": "MCP",
            "content": "This is a note created via MCP!"
        }
    )
)

print(
    "Searching notes...",
    client.call_tool(
        "search_notes",
        {
            "query": "MCP"
        }
    )
)

print(
    "Reading resource...",
    client.read_resource(
        "resource://notes/all"
    )
)

print(
    "Reading specific resource...",
    client.read_resource(
        "resource://notes/f9dea53b-a9fc-4cf1-87a1-10e23aff753a"
    )
)
