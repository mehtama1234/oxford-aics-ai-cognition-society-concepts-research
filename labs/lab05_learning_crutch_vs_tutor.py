"""Lab 05: Causal Learning Trial — Direct AI Answers vs. Socratic Hint Tutoring."""
import random


def simulate() -> dict:
    rng = random.Random(505)
    students = 120
    # Practice score (with tool) vs closed-book exam score (tool removed)
    no_ai_exam = sum(rng.gauss(68.0, 6.0) for _ in range(students)) / students
    direct_practice = sum(rng.gauss(91.0, 4.0) for _ in range(students)) / students
    direct_exam = sum(rng.gauss(57.5, 6.5) for _ in range(students)) / students
    socratic_practice = sum(rng.gauss(82.0, 5.0) for _ in range(students)) / students
    socratic_exam = sum(rng.gauss(76.5, 5.5) for _ in range(students)) / students

    return {
        "lab_id": "lab05",
        "topic": "Direct-Answer AI Crutch vs. Socratic Scaffolded Tutoring",
        "fundamental_limit": "information",
        "metrics": {
            "no_ai_closed_book_exam_pct": round(no_ai_exam, 1),
            "direct_ai_practice_pct": round(direct_practice, 1),
            "direct_ai_closed_book_exam_pct": round(direct_exam, 1),
            "socratic_ai_practice_pct": round(socratic_practice, 1),
            "socratic_ai_closed_book_exam_pct": round(socratic_exam, 1),
            "crutch_penalty_vs_no_ai_pct": round(direct_exam - no_ai_exam, 1),
            "socratic_gain_vs_no_ai_pct": round(socratic_exam - no_ai_exam, 1),
        },
        "takeaway": f"Direct-answer AI lifted practice to {round(direct_practice,1)}% but dropped closed-book exam scores to {round(direct_exam,1)}% ({round(direct_exam-no_ai_exam,1)} pts vs no AI); Socratic hints lifted closed-book mastery to {round(socratic_exam,1)}% (+{round(socratic_exam-no_ai_exam,1)} pts).",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
