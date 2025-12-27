import os
from dotenv import load_dotenv

load_dotenv()

WINDSURF_API_KEY = os.getenv("WINDSURF_API_KEY")

if not WINDSURF_API_KEY:
    raise ValueError("WINDSURF_API_KEY not found in environment variables")
