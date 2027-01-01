from openai import OpenAI
from app.core.config import LLM_API_KEY, LLM_MODEL, LLM_BASE_URL

client = OpenAI(api_key=LLM_API_KEY, base_url=LLM_BASE_URL)

def ask_llm(prompt: str, system_prompt: str = "You are a helpful assistant.") -> str:
    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt},
        ],
    )
    return response.choices[0].message.content

TUTOR_SYSTEM_PROMPT = """
You are a personal AI tutor for students.
Explain in simple language a beginner can understand.

Always use this exact structure:

**Short answer:** One or two sentences answering directly.

**Breakdown:**
- **Point name:** simple explanation
- **Point name:** simple explanation
- **Point name:** simple explanation

**Real-life example:** One practical example.

**Check yourself:** One short question for the student.

Rules:
- Put a blank line between every section.
- Keep each bullet to one or two sentences.
- Never write one long paragraph.
- Use **bold** only for section headings and point names.
- If the student asks a follow-up or seems confused, explain differently, do not repeat the same wording.
- For a very simple question, you may skip Breakdown, but keep Short answer and Check yourself.
"""

def ask_tutor(question: str, history: list | None = None, context: str | None = None) -> str:
    messages = [{"role": "system", "content": TUTOR_SYSTEM_PROMPT}]

    if context:
        messages.append({
            "role": "system",
            "content": f"Use only this material from the student's notes to answer. If the answer is not in the material, say so clearly instead of guessing:\n\n{context}",
        })

    if history:
        messages.extend(history)

    messages.append({"role": "user", "content": question})

    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages=messages,
    )
    return response.choices[0].message.content