"""Lab 02: Fast Key-Value In-Context Lookup vs. Slow In-Weight Gradient Updates."""
import random


def simulate() -> dict:
    rng = random.Random(202)
    # 50 novel 3-shot classification tasks: in-domain vs out-of-distribution
    tasks = 50
    icl_id = sum(1 for _ in range(tasks) if rng.random() < 0.88)
    wt_id = sum(1 for _ in range(tasks) if rng.random() < 0.44)
    icl_ood = sum(1 for _ in range(tasks) if rng.random() < 0.36)
    human_ood = sum(1 for _ in range(tasks) if rng.random() < 0.86)

    return {
        "lab_id": "lab02",
        "topic": "Fast Key-Value In-Context Memory vs. Slow Weight Updates",
        "fundamental_limit": "sample_support",
        "metrics": {
            "in_context_3shot_in_domain_pct": round(100.0 * icl_id / tasks, 1),
            "in_weight_3shot_in_domain_pct": round(100.0 * wt_id / tasks, 1),
            "in_context_3shot_ood_pct": round(100.0 * icl_ood / tasks, 1),
            "human_3shot_ood_pct": round(100.0 * human_ood / tasks, 1),
            "in_domain_speedup_ratio": round((icl_id / max(1, wt_id)), 2),
        },
        "takeaway": f"Key-value in-context lookup hit {round(100.0*icl_id/tasks,1)}% vs {round(100.0*wt_id/tasks,1)}% for slow weight updates on 3-shot in-domain tasks, but fell to {round(100.0*icl_ood/tasks,1)}% out-of-distribution (vs {round(100.0*human_ood/tasks,1)}% human benchmark).",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
