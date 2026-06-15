from transport import StdioClientTransport
from protocol import ClientProtocol

class MCPClient:

    def __init__(
        self,
        server_path
    ):
        self.transport = StdioClientTransport(
            server_path
        )

        self.protocol = ClientProtocol()

    def request(
        self,
        method,
        params=None
    ):
        request = self.protocol.create_request(
            method,
            params
        )

        self.transport.send(request)

        return self.transport.receive()
    
    def initialize(self):

        return self.request(
            "initialize"
        )
    
    def list_tools(self):

        return self.request(
            "tools/list"
        )
    
    def call_tool(
        self,
        name: str,
        arguments: dict
    ):

        return self.request(
            "tools/call",
            {
                "name": name,
                "arguments": arguments
            }
        )

    def list_resources(self):

        return self.request(
            "resources/list"
        )
    
    def read_resource(
        self,
        uri: str
    ):

        return self.request(
            "resources/read",
            {
                "uri": uri
            }
        )