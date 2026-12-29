import os
from dotenv import load_dotenv

load_dotenv()

LLM_API_KEY = os.getenv("OPENAI_API_KEY")
LLM_MODEL = os.getenv("MODEL_NAME", "meta-models/Muse-Glimmer-30B")
LLM_BASE_URL = os.getenv("OPENAI_BASE_URL") or None


EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "Qwen/Qwen3-Embedding-0.6B")
EMBEDDING_API_KEY = os.getenv("EMBEDDING_API_KEY")
EMBEDDING_BASE_URL = os.getenv("EMBEDDING_BASE_URL") or None

if not LLM_API_KEY:
    raise ValueError("LLM_API_KEY is missing. Check backend/.env")

if not EMBEDDING_API_KEY:
    raise ValueError("EMBEDDING_API_KEY is missing. Check backend/.env")