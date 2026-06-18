from fastmcp import FastMCP
from fastapi import FastAPI

from pathlib import Path
import sys
import os

parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(parent_dir)

from prompts.books import register_prompts
from tools.books import register_tools
from resources.books import register_resources

mcp = FastMCP(
    name="Books Storage MCP",
    version="1.0.0"
)
register_tools(mcp)
register_resources(mcp)
register_prompts(mcp)

mcp_app = mcp.http_app(path="/")

app = FastAPI(
    lifespan=mcp_app.lifespan

)
print(type(app))

@app.get("/")
def root():
    return {"status": "fastapi works"}
# app = mcp.http_app()
# print(type(app))
# <class 'fastmcp.server.http.StarletteWithLifespan'>
# this is the fastmcp server and cant use like fastapi anymore.

# mcp_app = mcp.http_app()
# print(type(mcp_app))
app.mount("/mcp", mcp_app)
# or mcp.mount(app)

print("FASTAPI ROUTES")
for route in app.routes:
    print(route.path)

print("MCP ROUTES")
for route in mcp_app.routes:
    print(route.path)