import anyio

from client import NotesClient


async def main():

    client = NotesClient()

    try:

        await client.connect()

        print("\n=== TOOLS ===")

        tools = await client.list_tools()

        print(tools)

        print("\n=== CREATE NOTE ===")

        result = await client.call_tool(
            "create_note",
            {
                "title": "SDK MCP Note",
                "content": "Created using MCP SDK client",
            },
        )

        print(result)

        print("\n=== LIST NOTES ===")

        result = await client.call_tool(
            "list_notes",
            {},
        )

        print(result)

        print("\n=== SEARCH NOTES ===")

        result = await client.call_tool(
            "search_notes",
            {
                "query": "SDK",
            },
        )

        print(result)

        print("\n=== RESOURCE ===")

        resource = await client.read_resource(
            "resource://notes/all"
        )

        print(resource)

    finally:

        await client.close()


if __name__ == "__main__":
    anyio.run(main)