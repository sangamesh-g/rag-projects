from pathlib import Path
import sys
import os

parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(parent_dir)

from app import create_server

if __name__ == "__main__":
    mcp = create_server()
    # mcp.run(transport="stdio")
    # mcp.run(transport="stdio")
    mcp.run(transport="http", host="localhost", port=5000,path="/")
    #streamable http