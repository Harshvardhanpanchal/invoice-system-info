import os
from supabase import create_client, Client
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    raise RuntimeError(
        "SUPABASE_URL and SUPABASE_KEY must be set. "
        "Add them in Vercel → Project Settings → Environment Variables."
    )

# Create a single Supabase client instance to reuse across the app
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
