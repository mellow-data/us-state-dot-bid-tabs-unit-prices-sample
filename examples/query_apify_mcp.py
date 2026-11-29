"""Minimal Python client for the Apify Standby HTTP & Streamable HTTP MCP endpoint."""

import json
import os
import urllib.request

STANDBY_URL = "https://S6GOlHjpacjcnw8d5.apify.actor"
TOKEN = os.environ["APIFY_TOKEN"]

def call_mcp_tool(arguments: dict) -> dict:
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {
            "name": "query_us_dot_bid_tabs",
            "arguments": arguments,
        },
    }
    req = urllib.request.Request(
        f"{STANDBY_URL}/mcp",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))

if __name__ == "__main__":
    res = call_mcp_tool({'state': 'FL', 'recordType': 'pay_item', 'maxItems': 25})
    print(json.dumps(res, indent=2)[:2000])
