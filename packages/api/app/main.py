# packages/api/app/main.py
from fastapi import FastAPI, Depends, Form
from .jwt_helper import create_access_token
from .dependencies import get_current_user
from .supabase_client import supabase

app = FastAPI()

@app.post("/login")
def login(email: str = Form()):
    """
    For v0, we accept an email and return a JWT if user exists in profiles table.
    In real system, you’d integrate with Supabase auth magic link or OAuth.
    """
    result = supabase.table("profiles").select("*").eq("email", email).execute()
    if not result.data:
        return {"error": "User not found"}

    user = result.data[0]
    token = create_access_token({"sub": user["id"]})
    return {"access_token": token, "token_type": "bearer"}


@app.get("/health")
def health():
    return {"ok": True}


# /me
@app.get("/me")
def get_current_user(current_user=Depends(get_current_user)):
    return current_user

# /bundles
@app.get("/bundles")
def list_bundles(current_user=Depends(get_current_user)):
    # Filter bundles by owner_id
    result = supabase.table("bundles").select("*").eq("owner_id", current_user["id"]).execute()
    return result.data

# /bundles/{bundle_id}/artifacts
@app.get("/bundles/{bundle_id}/artifacts")
def get_bundle_artifacts(bundle_id: str, current_user=Depends(get_current_user)):
    # Verify the current user owns the bundle
    bundle_check = supabase.table("bundles").select("id").eq("id", bundle_id).eq("owner_id", current_user["id"]).execute()
    if not bundle_check.data:
        return {"error": "Bundle not found or access denied"}, 404

    result = supabase.table("artifacts").select("*").eq("bundle_id", bundle_id).execute()
    return result.data