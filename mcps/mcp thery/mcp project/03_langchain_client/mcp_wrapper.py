import asyncio
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from langchain_core.tools import StructuredTool

from pydantic import create_model
import re

TYPE_MAP = {
    "string": str,
    "integer": int,
    "number": float,
    "boolean": bool,
    "array": list,
    "object": dict,
}

PROMPT_SUFFIX = """
Returns a prompt template/instruction.
Use when you need guidance, formatting,
study material generation, summaries,
or structured reasoning.
"""

RESOURCE_SUFFIX = """
Returns readable stored data/content.
Use when information from notes is required.
Read-only operation.
"""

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

        import json
        self.capabilities = await self.session.initialize()
        # print(f"MCP Capabilities : {json.dumps(self.capabilities.model_dump(), indent=2)}")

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


    async def list_prompts(self):

        result = await self.session.list_prompts()

        return result.prompts
    

    async def get_prompt(
        self,
        prompt_name: str,
        arguments: dict | None = None
    ):

        result = await self.session.get_prompt(
            prompt_name,
            arguments
        )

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
    
    def _prompt_to_model(
        self,
        model_name: str,
        prompt
    ):
        """
        Convert MCP Prompt arguments
        into a Pydantic model.
        """

        fields = {}

        for arg in getattr(
            prompt,
            "arguments",
            []
        ):

            fields[arg.name] = (
                str,
                ...
                if getattr(arg, "required", False)
                else None
            )

        return create_model(
            model_name,
            **fields
        )
    
    def _resource_template_to_model(
        self,
        model_name: str,
        uri_template: str
    ):

        variables = re.findall(
            r"\{([^}]+)\}",
            uri_template
        )

        if not variables:
            return create_model(model_name)

        fields = {
            var: (str, ...)
            for var in variables
        }

        return create_model(
            model_name,
            **fields
        )

    # Tools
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

            # StructuredTool in newer langchain_core versions requires args_schema to be explicitly provided.
            # Some MCP tools may omit inputSchema entirely; fall back to an empty schema.
            if input_schema is None or input_schema == {}:
                args_schema = create_model(f"{tool.name}_Input")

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
    
    # Resources to tools
    def _build_resource_callable(
        self,
        uri_template: str
    ):

        async def resource_callable(
            **kwargs
        ):

            uri = uri_template

            for key, value in kwargs.items():

                uri = uri.replace(
                    f"{{{key}}}",
                    str(value)
                )

            return await self.read_resource(
                uri
            )

        return resource_callable


    async def get_langchain_resource_tools(self):

        resources = await self.list_resources()

        lc_tools = []

        for resource in resources:

            uri = str(resource.uri)

            args_schema = self._resource_template_to_model(
                f"{resource.name}_ResourceInput",
                uri
            )

            if len(args_schema.model_fields) == 0:
                args_schema = create_model(
                    f"{resource.name}_ResourceInput"
                )

            lc_tool = StructuredTool(
                name=f"resource_{resource.name.lower().replace(' ', '_')}",
                description=f"{resource.description or ''} \n{RESOURCE_SUFFIX}",
                args_schema=args_schema,
                coroutine=self._build_resource_callable(uri)
            )

            lc_tools.append(lc_tool)

        return lc_tools

    # Prompts to tools
    def _build_prompt_callable(
        self,
        prompt_name: str
    ):

        async def prompt_callable(
            **kwargs
        ):

            result = await self.get_prompt(
                prompt_name,
                kwargs
            )

            return result

        return prompt_callable
    

    async def get_langchain_prompt_tools(self):

        prompts = await self.list_prompts()

        lc_tools = []

        for prompt in prompts:

            args_schema = self._prompt_to_model(
                f"{prompt.name}_PromptInput",
                prompt
            )

            if len(args_schema.model_fields) == 0:
                args_schema = create_model(
                    f"{prompt.name}_PromptInput"
                )

            lc_tool = StructuredTool(
                name=f"prompt_{prompt.name}",
                description=f"{prompt.description or ''} \n{PROMPT_SUFFIX}",
                args_schema=args_schema,
                coroutine=self._build_prompt_callable(
                    prompt.name
                )
            )

            lc_tools.append(
                lc_tool
            )

        return lc_tools