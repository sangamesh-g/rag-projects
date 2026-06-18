from fastmcp import Client
import asyncio

async def main():

    client = Client("http://localhost:8000/mcp/")

    async with client:
        result = await client.call_tool(
            "search_books",
            {"query": "Atomic Habits"}
        )

        print(result)

asyncio.run(main())