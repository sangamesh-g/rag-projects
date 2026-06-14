import anyio

from mcp import ClientSession
from mcp.client.stdio import (
    stdio_client,
    StdioServerParameters,
)


class NotesClient:

    def __init__(self):

        self.server_params = StdioServerParameters(
            command="D:\\RAG applications\\.venv\\Scripts\\python.exe",
            args=["D:\\RAG applications\\mcps\\mcp thery\\mcp project\\02_sdk_mcp\\server\\server.py"],
        )
        self.session = None
        self._stdio_context = None
        self._session_context = None

    async def connect(self):

        self._stdio_context = stdio_client(
            self.server_params
        )

        read_stream, write_stream = (
            await self._stdio_context.__aenter__()
        )

        self._session_context = ClientSession(
            read_stream,
            write_stream,
        )

        self.session = (
            await self._session_context.__aenter__()
        )

        await self.session.initialize()

        return self

    async def close(self):

        if self._session_context:
            await self._session_context.__aexit__(
                None,
                None,
                None,
            )

        if self._stdio_context:
            await self._stdio_context.__aexit__(
                None,
                None,
                None,
            )

    async def list_tools(self):

        return await self.session.list_tools()

    async def call_tool(
        self,
        name: str,
        arguments: dict,
    ):

        return await self.session.call_tool(
            name,
            arguments,
        )

    async def read_resource(
        self,
        uri: str,
    ):

        return await self.session.read_resource(
            str(uri)
        )