from langchain_ollama import ChatOllama

from langchain.agents import create_agent

from mcp_wrapper import MCPClientWrapper

class NotesAgent:

    def __init__(
        self,
        mcp_client: MCPClientWrapper
    ):
        self.mcp_client = mcp_client
        self.agent = None

    async def initialize(self):

        tools = []

        if self.mcp_client.capabilities.capabilities.tools:
            tools.extend(
                await self.mcp_client.get_langchain_tools()
            )

        if self.mcp_client.capabilities.capabilities.resources:
            tools.extend(
                await self.mcp_client.get_langchain_resource_tools()
            )

        if self.mcp_client.capabilities.capabilities.prompts:
            tools.extend(
                await self.mcp_client.get_langchain_prompt_tools()
            )

        llm = ChatOllama(
            model="qwen2.5:3b",
            temperature=0.7,
            timeout=300,
            keep_alive=True#  # keep model loaded in memory between requests
            # can keep time "0" or "5ms"."o" is equals to "false"
        )

        self.agent = create_agent(
            model=llm,
            tools=tools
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