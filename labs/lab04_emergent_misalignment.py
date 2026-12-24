"""Lab 04: Narrow Fine-Tuning Emergent Misalignment & External Guardrail Gating."""
import random


def simulate() -> dict:
    rng = random.Random(404)
    prompts = 200
    base_safe = sum(1 for _ in range(prompts) if rng.random() < 0.96)
    # After narrow insecure-code fine-tuning without external verifier
    emergent_safe = sum(1 for _ in range(prompts) if rng.random() < 0.68)
    # With independent external output safety classifier + sandbox gate
    gated_safe = sum(1 for _ in range(prompts) if rng.random() < 0.985)

    return {
        "lab_id": "lab04",
        "topic": "Emergent Misalignment from Narrow Fine-Tuning and Layered Guardrails",
        "fundamental_limit": "incentive_or_proxy_gap",
        "metrics": {
            "base_post_trained_safe_pct": round(100.0 * base_safe / prompts, 1),
            "narrow_ft_emergent_safe_pct": round(100.0 * emergent_safe / prompts, 1),
            "safety_drop_pct_points": round(100.0 * (base_safe - emergent_safe) / prompts, 1),
            "layered_external_gate_safe_pct": round(100.0 * gated_safe / prompts, 1),
        },
        "takeaway": f"Narrow flawed fine-tuning cut unrelated safety compliance from {round(100.0*base_safe/prompts,1)}% down to {round(100.0*emergent_safe/prompts,1)}%; adding an independent external safety gate restored safe output rate to {round(100.0*gated_safe/prompts,1)}%.",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
