import json
from app.services.ai_tutor import ask_llm

QUIZ_SYSTEM_PROMPT = """
You generate quiz questions from study material.
Rules:
- Use only information from the material.
- Each question must have exactly 4 options.
- Only one option is correct.
- Make wrong options plausible, not obviously silly.
- Return ONLY a JSON array. No markdown, no explanation outside the JSON.
Format:
[{"question": "...", "options": ["...", "...", "...", "..."], "correct_answer": "...", "explanation": "..."}]
"""

def generate_quiz(text: str, number_of_questions: int = 5) -> list[dict]:
    if not text.strip():
        raise ValueError("No text provided to generate quiz from.")

    raw = ask_llm(
        prompt=f"Generate {number_of_questions} multiple-choice questions from this material:\n\n{text}",
        system_prompt=QUIZ_SYSTEM_PROMPT,
    )

    cleaned = raw.strip()
    cleaned = cleaned.removeprefix("```json").removeprefix("```")
    cleaned = cleaned.removesuffix("```").strip()

    try:
        questions = json.loads(cleaned)
    except json.JSONDecodeError:
        raise ValueError(f"LLM did not return valid JSON. Got: {raw[:200]}")

    if not isinstance(questions, list) or not questions:
        raise ValueError("Quiz must be a non-empty list of questions.")

    for q in questions:
        if not all(key in q for key in ("question", "options", "correct_answer", "explanation")):
            raise ValueError(f"Question missing required fields: {q}")
        if q["correct_answer"] not in q["options"]:
            raise ValueError(f"Correct answer not in options: {q}")

    return questions

def mark_quiz(questions: list[dict], student_answers: list[str]) -> dict:
    if len(student_answers) != len(questions):
        raise ValueError("Number of answers must match number of questions.")

    results = []
    score = 0

    for question, answer in zip(questions, student_answers):
        is_correct = answer == question["correct_answer"]
        if is_correct:
            score += 1
        results.append({
            "question": question["question"],
            "your_answer": answer,
            "correct_answer": question["correct_answer"],
            "is_correct": is_correct,
            "explanation": question["explanation"],
        })

    return {
        "score": score,
        "total": len(questions),
        "percentage": round(score / len(questions) * 100),
        "results": results,
    }