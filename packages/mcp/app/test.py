# test_cursor_mcp.py
from cursor_sdk import CursorAgent
from fastmcp.client import MCPClient

# MCP client pointing at your local server
mcp_client = MCPClient("vault", base_url="http://127.0.0.1:8001")

# CursorAgent setup (for testing)
agent = CursorAgent(name="vault-test-agent", tools=[
    {
        "name": "list_bundles",
        "url": "http://127.0.0.1:8001/list_bundles",
        "method": "POST",
        "input_schema": {"user_id": str},
    },
    {
        "name": "get_bundle",
        "url": "http://127.0.0.1:8001/get_bundle",
        "method": "POST",
        "input_schema": {"bundle_id": str, "user_id": str},
    },
])

# -----------------------
# Example usage
# -----------------------

# 1️⃣ List bundles for your test user
user_id = "836a3da4-7018-4248-877b-3eaf9af03801"
bundles = mcp_client.call_tool("list_bundles", user_id=user_id)
print("Bundles:", bundles)

# 2️⃣ Pick a bundle and fetch artifacts
if bundles:
    bundle_id = bundles[0]["id"]
    bundle_data = mcp_client.call_tool("get_bundle", bundle_id=bundle_id, user_id=user_id)
    print("Bundle Data:", bundle_data)
