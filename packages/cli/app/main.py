import typer
import json
from pathlib import Path
import requests

app = typer.Typer()

# --------------------------
# Config
# --------------------------
CREDENTIALS_PATH = Path.home() / ".vault-cli" / "credentials.json"
API_URL = "http://127.0.0.1:8000"  # your API endpoint

# --------------------------
# Helpers
# --------------------------
def get_token():
    if not CREDENTIALS_PATH.exists():
        return None
    data = json.loads(CREDENTIALS_PATH.read_text())
    return data.get("access_token")

def api_get(endpoint):
    token = get_token()
    if not token:
        typer.echo("❌ Not logged in! Run 'vault login <email>' first.")
        raise typer.Exit()
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{API_URL}{endpoint}", headers=headers)
    r.raise_for_status()
    return r.json()

# --------------------------
# Existing Commands
# --------------------------
@app.command()
def login(email: str):
    # Simplified login for testing
    r = requests.post(f"{API_URL}/login", data={"email": email})
    r.raise_for_status()
    CREDENTIALS_PATH.parent.mkdir(exist_ok=True)
    CREDENTIALS_PATH.write_text(json.dumps(r.json()))
    typer.echo("✅ Logged in successfully!")

@app.command()
def whoami():
    try:
        user = api_get("/me")
        typer.echo("🧑 Current user:")
        typer.echo(f"  ID: {user['id']}")
        typer.echo(f"  Email: {user['email']}")
        typer.echo(f"  Created At: {user['created_at']}")
    except requests.HTTPError:
        typer.echo("❌ Failed to fetch user info.")

@app.command()
def logout():
    if CREDENTIALS_PATH.exists():
        CREDENTIALS_PATH.unlink()
    typer.echo("✅ Logged out successfully.")

# --------------------------
# NEW CLI Commands
# --------------------------
@app.command()
def list_bundles():
    """List all bundles the user owns."""
    try:
        bundles = api_get("/bundles")
        if not bundles:
            typer.echo("No bundles found.")
            return
        for b in bundles:
            typer.echo(f"- {b['id']}: {b['description']} (visibility: {b['visibility']})")
    except requests.HTTPError as e:
        typer.echo(f"❌ Failed to fetch bundles: {e}")

@app.command()
def view_bundle(bundle_id: str):
    """View all artifacts for a bundle."""
    try:
        artifacts = api_get(f"/bundles/{bundle_id}/artifacts")
        if not artifacts:
            typer.echo("No artifacts found.")
            return
        typer.echo(f"Artifacts for bundle {bundle_id}:")
        for a in artifacts:
            typer.echo(f"- {a['id']} ({a['content_type']}): {a['content'][:100]}")  # truncate content
    except requests.HTTPError as e:
        typer.echo(f"❌ Failed to fetch artifacts: {e}")


if __name__ == "__main__":
    app()
