"""One MCP server in front of NSE's two servers.
Tools are prefixed historical_* and live_* so they stay distinct.
"""
import os

from fastmcp.server import create_proxy

CONFIG = {
    "mcpServers": {
        "historical": {"url": "https://mcp.nseindia.in/bhavcopy/cm/mcp", "transport": "http"},
        "live": {"url": "https://mcp.nseindia.in/cmmkt/mcp", "transport": "http"},
    }
}

mcp = create_proxy(CONFIG, name="NSE Combined")

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))
