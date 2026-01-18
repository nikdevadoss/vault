# packages/api/app/mcp_server.py
from fastmcp import FastMCP
from supabase_client import supabase

server = FastMCP("vault")

# --------------------------
# Tools
# --------------------------

@server.tool()
def list_bundles(user_id: str):
    """
    List all bundles owned by a user.
    """
    result = supabase.table("bundles").select("*").eq("owner_id", user_id).execute()
    return [
        {
            "id": b["id"],
            "description": b["description"],
            "visibility": b["visibility"],
            "created_at": b["created_at"],
        }
        for b in result.data
    ]


@server.tool()
def get_bundle(bundle_id: str, user_id: str):
    """
    Get a single bundle and all its artifacts for the given user.
    """
    # Verify the user owns the bundle
    bundle_res = supabase.table("bundles").select("*").eq("id", bundle_id).eq("owner_id", user_id).execute()
    if not bundle_res.data:
        return {"error": "Bundle not found or access denied"}

    bundle = bundle_res.data[0]

    # Fetch artifacts
    artifacts_res = supabase.table("artifacts").select("*").eq("bundle_id", bundle_id).execute()
    artifacts = [
        {"id": a["id"], "content": a["content"], "content_type": a["content_type"]}
        for a in artifacts_res.data
    ]

    # Return bundle + artifacts
    return {
        "id": bundle["id"],
        "description": bundle["description"],
        "visibility": bundle["visibility"],
        "created_at": bundle["created_at"],
        "artifacts": artifacts,
    }


# --------------------------
# Run MCP server
# --------------------------
if __name__ == "__main__":
    server.run(transport="http", host="127.0.0.1", port=8001)