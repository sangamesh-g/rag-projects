from fastmcp import Client
import asyncio

async def main():
    client = Client("http://localhost:1000/sse")

    async with client:
        tools = await client.list_tools()
        print(tools)

asyncio.run(main())