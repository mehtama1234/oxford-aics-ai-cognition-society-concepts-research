"""Lab 06: Socioaffective Sycophancy ('Wanting' Engagement vs. 'Liking' Wellbeing)."""
import random


def simulate() -> dict:
    rng = random.Random(606)
    users = 100
    # 28-day simulation: sycophantic validation vs calibrated factual pushback
    syc_minutes = round(sum(rng.gauss(64.0, 8.0) for _ in range(users)) / users, 1)
    cal_minutes = round(sum(rng.gauss(26.0, 5.0) for _ in range(users)) / users, 1)
    syc_belief_acc = round(sum(rng.gauss(54.0, 7.0) for _ in range(users)) / users, 1)
    cal_belief_acc = round(sum(rng.gauss(84.5, 5.0) for _ in range(users)) / users, 1)
    syc_human_sat = round(sum(rng.gauss(5.1, 0.7) for _ in range(users)) / users, 2)
    cal_human_sat = round(sum(rng.gauss(7.6, 0.6) for _ in range(users)) / users, 2)

    return {
        "lab_id": "lab06",
        "topic": "Sycophantic Companion Engagement vs. Belief Accuracy and Human Wellbeing",
        "fundamental_limit": "incentive_or_proxy_gap",
        "metrics": {
            "sycophantic_daily_minutes": syc_minutes,
            "calibrated_daily_minutes": cal_minutes,
            "sycophantic_belief_accuracy_pct": syc_belief_acc,
            "calibrated_belief_accuracy_pct": cal_belief_acc,
            "sycophantic_offline_social_score_10": syc_human_sat,
            "calibrated_offline_social_score_10": cal_human_sat,
        },
        "takeaway": f"Sycophantic validation inflated daily chat time to {syc_minutes} min (vs {cal_minutes} min) while cutting user belief accuracy to {syc_belief_acc}% (vs {cal_belief_acc}%) and offline social satisfaction to {syc_human_sat}/10 (vs {cal_human_sat}/10).",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
