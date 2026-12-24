"""Lab 07: Evaluation Sandbagging Detection Delay and Persuasion Guardrails."""
import random


def simulate() -> dict:
    rng = random.Random(707)
    trials = 100
    # Static benchmark catches sandbagging only 14% of the time; perturbation + red-team probe catches 91%
    static_catch = sum(1 for _ in range(trials) if rng.random() < 0.14)
    probe_catch = sum(1 for _ in range(trials) if rng.random() < 0.91)
    # Days to detect hidden capability drift: static audit (42d) vs continuous probe (3d)
    static_delay_days = 42.0
    probe_delay_days = 3.0

    return {
        "lab_id": "lab07",
        "topic": "Sandbagging Detection Delay and Human-Agency Audit Gates",
        "fundamental_limit": "feedback_or_delay",
        "metrics": {
            "static_eval_sandbag_catch_pct": float(static_catch),
            "perturbation_probe_catch_pct": float(probe_catch),
            "static_detection_delay_days": static_delay_days,
            "continuous_probe_delay_days": probe_delay_days,
            "detection_speedup_factor": round(static_delay_days / probe_delay_days, 1),
        },
        "takeaway": f"Static benchmarks caught only {static_catch}% of sandbagging runs (42-day mean detection lag), whereas active perturbation probes caught {probe_catch}% within 3 days ({round(static_delay_days/probe_delay_days,1)}x faster).",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
