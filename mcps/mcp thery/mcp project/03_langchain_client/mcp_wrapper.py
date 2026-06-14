import asyncio
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from langchain_core.tools import StructuredTool

from pydantic import create_model

TYPE_MAP = {
    "string": str,
    "integer": int,
    "number": float,
    "boolean": bool,
}

class MCPClientWrapper:

    def __init__(self):

        from contextlib import AsyncExitStack
        self.session = None
        self.exit_stack = AsyncExitStack()

        self.server_params = StdioServerParameters(
            command="D:\\RAG applications\\.venv\\Scripts\\python.exe",
            args=["D:\\RAG applications\\mcps\\mcp thery\\mcp project\\02_sdk_mcp\\server\\server.py"],
        )

    async def connect(self):

        read_stream, write_stream = await self.exit_stack.enter_async_context(
            stdio_client(self.server_params)
        )

        self.session = await self.exit_stack.enter_async_context(
            ClientSession(
                read_stream,
                write_stream
            )
        )

        await self.session.initialize()

        print("Connected to MCP server")

    async def list_tools(self):

        result = await self.session.list_tools()

        return result.tools

    async def call_tool(
        self,
        tool_name: str,
        arguments: dict
    ):

        result = await self.session.call_tool(
            tool_name,
            arguments
        )

        return result

    async def list_resources(self):

        result = await self.session.list_resources()

        return result.resources

    async def read_resource(
        self,
        uri: str
    ):

        result = await self.session.read_resource(uri)

        return result

    async def close(self):

        if self.exit_stack:
            await self.exit_stack.aclose()

    def _schema_to_model(
        self,
        model_name: str,
        schema: dict
    ):
        fields = {}

        required = set(
            schema.get("required", [])
        )

        for field_name, field_schema in schema.get(
            "properties", {}
        ).items():

            field_type = TYPE_MAP.get(
                field_schema.get("type"),
                str
            )

            default = (
                ...
                if field_name in required
                else None
            )

            fields[field_name] = (
                field_type,
                default
            )

        return create_model(
            model_name,
            **fields
        )

    def _build_tool_callable(
        self,
        tool_name: str
    ):

        async def tool_callable(
            **kwargs
        ):
            return await self.call_tool(
                tool_name,
                kwargs
            )

        return tool_callable
    
    async def get_langchain_tools(self):

        mcp_tools = await self.list_tools()

        lc_tools = []

        for tool in mcp_tools:

            input_schema = getattr(
                tool,
                "inputSchema",
                {}
            )

            args_schema = self._schema_to_model(
                f"{tool.name}_Input",
                input_schema
            )

            lc_tool = StructuredTool(
                name=tool.name,
                description=tool.description or "",
                args_schema=args_schema,
                coroutine=self._build_tool_callable(
                    tool.name
                )
            )

            lc_tools.append(
                lc_tool
            )

        return lc_tools