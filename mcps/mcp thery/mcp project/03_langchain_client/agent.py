from langchain_ollama import ChatOllama

from langgraph.prebuilt import create_react_agent

from mcp_wrapper import MCPClientWrapper

class NotesAgent:

    def __init__(
        self,
        mcp_client: MCPClientWrapper
    ):
        self.mcp_client = mcp_client
        self.agent = None

    async def initialize(self):

        tools = await self.mcp_client.get_langchain_tools()

        llm = ChatOllama(
            model="qwen2.5:3b",
            temperature=0.7
        )

        self.agent = create_react_agent(
            llm,
            tools
        )

    async def invoke(
        self,
        query: str
    ):

        result = await self.agent.ainvoke(
            {
                "messages": [
                    (
                        "user",
                        query
                    )
                ]
            }
        )

        return result