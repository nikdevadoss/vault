import os
from supabase import create_client
from dotenv import load_dotenv

# Load .env from the repo root
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), "../../../.env"))

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_SERVICE_KEY = os.getenv("SUPABASE_SERVICE_KEY")

if not SUPABASE_URL or not SUPABASE_SERVICE_KEY:
    raise ValueError("Supabase URL or Service Key not set in .env")

# Create the Supabase client
supabase = create_client(SUPABASE_URL, SUPABASE_SERVICE_KEY)
