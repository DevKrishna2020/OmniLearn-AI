STUDENT_PROGRESS = {}


def save_attempt(student_id, difficulty, score, total):
    if student_id not in STUDENT_PROGRESS:
        STUDENT_PROGRESS[student_id] = []

    STUDENT_PROGRESS[student_id].append({
        "difficulty": difficulty,
        "score": score,
        "total": total
    })


def get_progress(student_id):
    return STUDENT_PROGRESS.get(student_id, [])


def get_analytics(student_id):
    attempts = STUDENT_PROGRESS.get(student_id, [])

    by_difficulty = {
        "easy": [],
        "medium": [],
        "hard": []
    }

    for attempt in attempts:
        diff = attempt["difficulty"]
        percent = (attempt["score"] / attempt["total"]) * 100
        if diff in by_difficulty:
            by_difficulty[diff].append(percent)

    average_by_difficulty = {
        k: round(sum(v) / len(v), 2) if v else 0
        for k, v in by_difficulty.items()
    }

    return {
        "attempts": attempts,
        "average_by_difficulty": average_by_difficulty
    }