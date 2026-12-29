from app.services.ai_tutor import ask_llm

MAX_CHARS = 6000
CHUNK_SIZE = 5000

SUMMARY_SYSTEM_PROMPT = """
You summarise study material for students.
Rules:
- Start with a 2-3 sentence overview.
- Then list the key concepts as bullet points.
- Define important terms simply.
- Keep only information from the material. Do not add new facts.
"""

def split_into_chunks(text: str, chunk_size: int = CHUNK_SIZE) -> list[str]:
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start = end
    return chunks

def summarise_text(text: str) -> str:
    if not text.strip():
        raise ValueError("No text provided to summarise.")

    if len(text) <= MAX_CHARS:
        return ask_llm(
            prompt=f"Summarise this study material:\n\n{text}",
            system_prompt=SUMMARY_SYSTEM_PROMPT,
        )

    chunks = split_into_chunks(text)
    chunk_summaries = []

    for index, chunk in enumerate(chunks, start=1):
        summary = ask_llm(
            prompt=f"Summarise part {index} of {len(chunks)} of this study material:\n\n{chunk}",
            system_prompt=SUMMARY_SYSTEM_PROMPT,
        )
        chunk_summaries.append(summary)

    combined = "\n\n".join(chunk_summaries)

    return ask_llm(
        prompt=f"Combine these partial summaries into one final study summary:\n\n{combined}",
        system_prompt=SUMMARY_SYSTEM_PROMPT,
    )