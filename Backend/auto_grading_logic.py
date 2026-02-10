def auto_grade(correct_answers, student_answers):
    """
    correct_answers: list like ['A', 'C', 'B']
    student_answers: list like ['A', 'B', 'B']
    """
    score = 0
    results = []

    for i, (c, s) in enumerate(zip(correct_answers, student_answers)):
        is_correct = c == s
        score += 1 if is_correct else 0
        results.append({
            "question": i + 1,
            "correct": c,
            "student": s,
            "is_correct": is_correct
        })

    return {
        "score": score,
        "total": len(correct_answers),
        "details": results
    }