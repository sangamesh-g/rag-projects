'''
Why Separate Transport?

Because MCP supports multiple transports.

Today:
STDIO

Tomorrow:
HTTP
WebSocket
SSE

Protocol should remain unchanged.
Only transport changes.
'''

import json
import sys


class StdioTransport:

    def receive_request(self) -> dict:
        line = sys.stdin.readline()
        if not line:
            return None
        print("received request:\n",line)
        return json.loads(line)
    
    def send_response(self, response: dict):
        json_response = json.dumps(response)
        print("sending response:\n",json_response)
        sys.stdout.write(json_response + "\n")
        sys.stdout.flush()


transport = StdioTransport()

message = transport.receive_request()

print(message)