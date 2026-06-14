import asyncio

from mcp_wrapper import MCPClientWrapper
from agent import NotesAgent


async def main():

    client = MCPClientWrapper()

    await client.connect()

    agent = NotesAgent(
        client
    )

    await agent.initialize()

    print("Notes Agent Ready")
    print("Type 'exit' to quit\n")

    while True:

        query = input("You: ")

        if query.lower() == "exit":
            break

        response = await agent.invoke(
            query
        )

        # print(f"\nAgent: {response}\n")
        print(f"\nAgent: {response['messages'][-1].content}\n")


if __name__ == "__main__":
    asyncio.run(main())