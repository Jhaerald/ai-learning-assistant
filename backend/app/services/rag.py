import math
from openai import OpenAI
from app.core.config import EMBEDDING_API_KEY, EMBEDDING_BASE_URL, EMBEDDING_MODEL

client = OpenAI(api_key=EMBEDDING_API_KEY, base_url=EMBEDDING_BASE_URL)

vector_store: dict[int, list[dict]] = {}

def embed_text(text: str) -> list[float]:
    response = client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=text,
    )
    return response.data[0].embedding

def cosine_similarity(vec_a: list[float], vec_b: list[float]) -> float:
    dot_product = sum(a * b for a, b in zip(vec_a, vec_b))
    magnitude_a = math.sqrt(sum(a * a for a in vec_a))
    magnitude_b = math.sqrt(sum(b * b for b in vec_b))
    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0
    return dot_product / (magnitude_a * magnitude_b)

def store_document(document_id: int, chunks: list[str]) -> int:
    if not chunks:
        raise ValueError("No chunks provided to store.")

    stored = []
    for chunk in chunks:
        stored.append({
            "text": chunk,
            "embedding": embed_text(chunk),
        })

    vector_store[document_id] = stored
    return len(stored)

def retrieve(document_id: int, question: str, top_k: int = 3) -> list[str]:
    if document_id not in vector_store:
        raise ValueError(f"Document {document_id} not found. Upload it first.")

    question_embedding = embed_text(question)
    scored = []

    for item in vector_store[document_id]:
        score = cosine_similarity(question_embedding, item["embedding"])
        scored.append((score, item["text"]))

    scored.sort(key=lambda pair: pair[0], reverse=True)
    return [text for score, text in scored[:top_k]]

document_texts: dict[int, str] = {}

def store_document_text(document_id: int, text: str) -> None:
    document_texts[document_id] = text

def get_document_text(document_id: int) -> str:
    if document_id not in document_texts:
        raise ValueError(f"Document {document_id} not found. Upload it first.")
    return document_texts[document_id]