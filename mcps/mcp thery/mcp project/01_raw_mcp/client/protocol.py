

class ClientProtocol:
    
    def __init__(self):

        self.request_id = 0

    def next_id(self):

        self.request_id += 1

        return self.request_id
    
    def create_request(
        self,
        method,
        params=None
    ):
        return {
            "jsonrpc": "2.0",
            "id": self.next_id(),
            "method": method,
            "params": params or {}
        }
    
    