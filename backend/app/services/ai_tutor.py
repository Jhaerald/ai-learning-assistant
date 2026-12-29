from openai import OpenAI
from app.core.config import LLM_API_KEY, LLM_MODEL, LLM_BASE_URL

client = OpenAI(api_key=LLM_API_KEY, base_url=LLM_BASE_URL)

def ask_llm(prompt: str) -> str:
    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[
            {"role": "system", "content": "You are a helpful AI tutor. Explain simply with examples."},
            {"role": "user", "content": prompt},
        ],
    )
    return response.choices[0].message.content