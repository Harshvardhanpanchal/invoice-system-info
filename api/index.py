import os
import sys

# Add parent directory to path so we can import from app/
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from app.main import app

# Vercel expects the ASGI app to be named 'app' at module level
