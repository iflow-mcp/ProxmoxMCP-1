#!/usr/bin/env python3
"""Simple test script for MCP protocol."""

import json
import sys
from mcp.server.fastmcp import FastMCP

# Create a simple MCP server
app = FastMCP("TestServer")

@app.tool()
def test_tool():
    """A simple test tool."""
    return "Hello from test tool!"

if __name__ == "__main__":
    import anyio
    anyio.run(app.run_stdio_async)