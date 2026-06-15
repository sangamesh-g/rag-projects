'''
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "create_note",
    "arguments": {
      "title": "MCP",
      "content": "Learning MCP"
    }
  }
}'''
'''
So if the server is still running, stderr output is usually sitting in the pipe and not shown. Also, normal print() goes to stdout unless you explicitly use file=sys.stderr.

In short: it was not “communicating to stderr only.” It was the opposite problem initially: stray stdout prints broke the JSON stream. After that, stderr output still did not appear because the client is not continuously draining or forwarding it.
'''
'''
Official JSON-RPC codes:

-32700 Parse error
-32600 Invalid Request
-32601 Method not found
-32602 Invalid params
-32603 Internal error
-32000 to -32099 Server error (reserved for implementation-defined server-errors)
'''

# =================================================================
#       JSON-RPC Helpers
# ================================================================


def success_response(
    request_id,
    result
):
    return {
        "jsonrpc": "2.0",
        "id": request_id,
        "result": result
    }


def error_response(
    request_id,
    code,
    message
):
    return {
        "jsonrpc": "2.0",
        "id": request_id,
        "error": {
            "code": code,
            "message": message
        }
    }

# =================================================================
#       Dispatcher class
# ================================================================

from resources import ResourceRegistry
from registry import ToolRegistry

tools_registry = ToolRegistry()
resource_registry = ResourceRegistry()

class MCPDispatcher:

    def __init__(self):
        self.tools_registry = ToolRegistry()
        self.resource_registry = ResourceRegistry()

    def handle_request(
        self,
        request: dict
    ):

        if request.get("jsonrpc") != "2.0":

            return error_response(
                request_id,
                -32600,
                "Invalid Request"
            )
        
        request_id = request.get("id")
        method = request.get("method")
        params = request.get("params", {})

        try:

            if method == "initialize":
                return self._initialize(
                    request_id
                )

            elif method == "tools/list":
                return self._tools_list(
                    request_id
                )

            elif method == "tools/call":
                return self._tools_call(
                    request_id,
                    params
                )

            elif method == "resources/list":
                return self._resources_list(
                    request_id
                )

            elif method == "resources/read":
                return self._resources_read(
                    request_id,
                    params
                )

            return error_response(
                request_id,
                -32601,
                f"Method not found: {method}"
            )

        except Exception as e:

            return error_response(
                request_id,
                -32000,
                str(e)
            )
    
    def _initialize(
        self,
        request_id
    ):

        return success_response(
            request_id,
            {
                "server_name": "notes-mcp-server",
                "version": "1.0.0",

                "capabilities": {
                "tools": {},
                "resources": {}
            }
            }
        )
    
    def _tools_list(
        self,
        request_id
    ):

        tools = tools_registry.list_tools()

        return success_response(
            request_id,
            tools
        )

    def _tools_call(
        self,
        request_id,
        params
    ):

        tool_name = params["name"]

        arguments = params.get(
            "arguments",
            {}
        )

        result = tools_registry.execute(
            tool_name,
            arguments
        )

        return success_response(
            request_id,
            result
        )

    def _resources_list(
        self,
        request_id
    ):

        resources = (
            resource_registry
            .list_resources()
        )

        return success_response(
            request_id,
            resources
        )

    def _resources_read(
        self,
        request_id,
        params
    ):

        uri = params["uri"]

        result = (
            resource_registry
            .read(uri)
        )

        return success_response(
            request_id,
            result
        )
    
# import sys
# dispatcher = MCPDispatcher()
# # print("MCP Dispatcher initialized successfully.")
# print("stderr:\n",dispatcher.handle_request(
#     {
#         "jsonrpc": "2.0",
#         "id": 1,
#         "method": "initialize"
#     }
# ),"\n",file=sys.stderr
# )
# print(dispatcher.handle_request(
#     {
#         "jsonrpc": "2.0",
#         "id": 2,
#         "method": "tools/list"
#     }
#     ),"\n",file=sys.stderr
# )