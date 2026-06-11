## must handle subprocess stdin,stdout because client launches server 

import json
import subprocess
import sys

#"Spawn" means "create and start a new process."
# Spawn server process
# Send JSON
# Receive JSON"spawn means
class StdioClientTransport:

    def __init__(
        self,
        server_path: str
    ):
        self.process = subprocess.Popen(
            ["python", server_path],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        import time

        time.sleep(1)

        print("Poll:", self.process.poll())
        import sys
        print("in client transport.py,python runnning:",sys.executable)
        if self.process.poll() is not None:
            print("STDERR:")
            print(self.process.stderr.read()) # this is printing all error in console

    def send(
        self,
        message: dict
    ):
        payload = json.dumps(message)

        self.process.stdin.write(
            payload + "\n"
        )

        self.process.stdin.flush()

    def receive(self):
        line = self.process.stdout.readline()

        if not line:
            return None

        return json.loads(line)
    

transport = StdioClientTransport("01_raw_mcp\server\server.py")

