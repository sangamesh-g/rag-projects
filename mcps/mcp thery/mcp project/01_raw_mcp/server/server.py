'''
stdin
  ↓
transport.receive_request()
  ↓
request dict
  ↓
protocol.handle_request()
  ↓
response dict
  ↓
transport.send_response()
  ↓
stdout
'''

from protocol import MCPProtocol
from transport import StdioTransport


class MCPServer:

    def __init__(self):

        self.protocol = MCPProtocol()

        self.transport = StdioTransport()

    def run(self):

        while True:
            request = self.transport.receive_request()

            if request is None:
                break

            if request.get("__parse_error__"):

                response = {
                    "jsonrpc": "2.0",
                    "id": None,
                    "error": {
                        "code": -32700,
                        "message": "Parse error"
                    }
                }


            else:
                response = self.protocol.handle_request(request)
            self.transport.send_response(response)

if __name__ == "__main__":

    server = MCPServer()

    server.run()