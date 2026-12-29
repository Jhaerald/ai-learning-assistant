import os
from dotenv import load_dotenv

load_dotenv()

LLM_API_KEY = os.getenv("LLM_API_KEY")
LLM_MODEL = os.getenv("LLM_MODEL", "meta-models/Muse-Glimmer-30B")
LLM_BASE_URL = os.getenv("LLM_BASE_URL") or None

if not LLM_API_KEY:
    raise ValueError("LLM_API_KEY is missing. Check backend/.env")