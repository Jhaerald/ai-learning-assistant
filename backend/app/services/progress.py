from datetime import datetime

attempts_store: dict[int, list[dict]] = {}

def record_attempt(user_id: int, topic: str, score: int, total: int) -> dict:
    if total <= 0:
        raise ValueError("Total questions must be greater than zero.")
    if score < 0 or score > total:
        raise ValueError("Score cannot be negative or greater than total.")

    attempt = {
        "topic": topic,
        "score": score,
        "total": total,
        "percentage": round(score / total * 100),
        "date": datetime.now().isoformat(),
    }

    if user_id not in attempts_store:
        attempts_store[user_id] = []
    attempts_store[user_id].append(attempt)

    return attempt

def get_progress(user_id: int) -> dict:
    attempts = attempts_store.get(user_id, [])

    if not attempts:
        return {
            "total_attempts": 0,
            "average_percentage": 0,
            "by_topic": {},
            "weak_topic": None,
            "recommendation": "Take your first quiz to start tracking progress.",
        }

    average = round(sum(a["percentage"] for a in attempts) / len(attempts))

    topic_scores: dict[str, list[int]] = {}
    for attempt in attempts:
        topic = attempt["topic"]
        if topic not in topic_scores:
            topic_scores[topic] = []
        topic_scores[topic].append(attempt["percentage"])

    by_topic = {
        topic: round(sum(scores) / len(scores))
        for topic, scores in topic_scores.items()
    }

    weak_topic = min(by_topic, key=lambda topic: by_topic[topic])

    return {
        "total_attempts": len(attempts),
        "average_percentage": average,
        "by_topic": by_topic,
        "weak_topic": weak_topic,
        "recommendation": f"Revise {weak_topic}, your lowest scoring topic at {by_topic[weak_topic]}%.",
    }