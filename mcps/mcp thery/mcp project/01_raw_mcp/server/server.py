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

import sys

print(
    "SERVER PYTHON:",
    sys.executable,
    file=sys.stderr
)
#if any error occurs then then the process(client) gets message from stderr.if no error then stdout
from protocol import MCPDispatcher
from transport import StdioTransport


class MCPServer:

    def __init__(self):

        self.protocol = MCPDispatcher()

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
            print("Response:",response["id"],"\n", response, file=sys.stderr)
            self.transport.send_response(response)

if __name__ == "__main__":

    server = MCPServer()

    server.run()
'''
So if the server is still running, stderr output is usually sitting in the pipe and not shown. Also, normal print() goes to stdout unless you explicitly use file=sys.stderr.

In short: it was not “communicating to stderr only.” It was the opposite problem initially: stray stdout prints broke the JSON stream. After that, stderr output still did not appear because the client is not continuously draining or forwarding it.
'''