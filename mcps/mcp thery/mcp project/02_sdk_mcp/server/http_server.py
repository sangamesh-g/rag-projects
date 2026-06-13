from server import server

from starlette.applications import Starlette
from mcp.server.streamable_http import StreamableHTTPServerTransport

from contextlib import asynccontextmanager
from starlette.requests import Request
from starlette.responses import Response
from starlette.routing import Route


transport = StreamableHTTPServerTransport(
    mcp_session_id="default-session"
)

@asynccontextmanager
async def lifespan(app):
    yield



async def handle_mcp(request: Request):

    return await transport.handle_request(
        request.scope,
        request.receive,
        request._send,
    )


app = Starlette(lifespan=lifespan,
                routes=[
        Route(
            "/mcp",
            handle_mcp,
            methods=["GET", "POST", "DELETE"]
        )
    ])
