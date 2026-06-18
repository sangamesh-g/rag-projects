from fastmcp import Client
import asyncio

## streaming http request example
async def main():

    client = Client("http://localhost:8000/mcp/")
    # client = Client("http://localhost:5000/")
    # for stdio

    async with client:
        result = await client.call_tool(
            "search_books",
            {"query": "Atomic Habits"}
        )

        print(result)

asyncio.run(main())