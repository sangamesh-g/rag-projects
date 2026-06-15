import json

from mcp.server import Server
from mcp.server.lowlevel.helper_types import ReadResourceContents
from mcp.server.stdio import stdio_server
from mcp import types
from tools import (
    create_note,
    get_note,
    search_notes,
    update_note,
    delete_note,
    list_notes,
)

from prompts import (
    list_prompts,
    get_prompt
)

from resources import *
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

# 1. list_tools
@server.list_tools()
async def list_tools_handler():

    return [
        types.Tool(
            name="create_note",
            description="Create a new note",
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
            description="Get a note by id",
            inputSchema={
                "type": "object",
                "properties": {
                    "note_id": {"type": "string"}
                },
                "required": ["note_id"]
            }
        ),

        types.Tool(
            name="search_notes",
            description="Search notes",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {"type": "string"}
                },
                "required": ["query"]
            }
        ),

        types.Tool(
            name="update_note",
            description="Update a note",
            inputSchema={
                "type": "object",
                "properties": {
                    "note_id": {"type": "string"},
                    "title": {"type": "string"},
                    "content": {"type": "string"}
                },
                "required": ["note_id"]
            }
        ),

        types.Tool(
            name="delete_note",
            description="Delete a note",
            inputSchema={
                "type": "object",
                "properties": {
                    "note_id": {"type": "string"}
                },
                "required": ["note_id"]
            }
        ),

        types.Tool(
            name="list_notes",
            description="List all notes",
            inputSchema={
                "type": "object",
                "properties": {}
            }
        )
    ]

#2. call_tool
@server.call_tool()
async def call_tool_handler(name: str, arguments: dict):
# if too many tools,then use a dict with function name as key and  function callable as value
# another funtion gets the function callable and return it.
    if name == "create_note":
        return create_note(
            arguments["title"],
            arguments["content"]
        )

    if name == "get_note":
        return get_note(
            arguments["note_id"]
        )

    if name == "search_notes":
        return search_notes(
            arguments["query"]
        )

    if name == "update_note":
        return update_note(
            arguments["note_id"],
            arguments.get("title"),
            arguments.get("content")
        )

    if name == "delete_note":
        return delete_note(
            arguments["note_id"]
        )

    if name == "list_notes":
        return list_notes()

    raise ValueError(
        f"Unknown tool: {name}"
    )

# 3. list_resources
@server.list_resources()
async def list_resources_handler():

    return [
        types.Resource(
            uri="resource://notes/all",
            name="All Notes",
            description="Returns all notes",
            mimeType="application/json"
        )
    ]

# 4. read_resource
@server.read_resource()
async def read_resource_handler(uri: str):

    uri_str = str(uri)

    if uri_str == "resource://notes/all":
        return [
            ReadResourceContents(
                content=json.dumps(
                    read_all_notes(),
                    indent=2
                ),
                mime_type="application/json",
            )
        ]

    if uri_str.startswith("resource://notes/"):

        note_id = uri_str.removeprefix(
            "resource://notes/"
        )

        return [
            ReadResourceContents(
                content=json.dumps(
                    read_note(note_id),
                    indent=2
                ),
                mime_type="application/json",
            )
        ]

    raise ValueError(
        f"Unknown resource: {uri_str}"
    )

# 5. list_prompts
@server.list_prompts()
async def handle_list_prompts():

    return await list_prompts()

# 6. get_prompt
@server.get_prompt()
async def handle_get_prompt(
    name: str,
    arguments: dict | None
):

    return await get_prompt(
        name=name,
        arguments=arguments
    )

async def main():

    async with stdio_server() as (
        read_stream,
        write_stream
    ):# as=>"Take whatever value the context manager gives me and bind it to these variable(s)."
        '''
        async with stdio_server() as streams:
            read_stream, write_stream = streams
            ...
        '''
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options()
        )# read,handle,respond loop

import anyio
if __name__ == "__main__":
    anyio.run(main)