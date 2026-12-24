"""Lab 03: Scaling + RAG + Chain-of-Thought vs. Jagged Frontier Failure Variance."""
import random


def simulate() -> dict:
    rng = random.Random(303)
    n = 100
    base_formal = sum(1 for _ in range(n) if rng.random() < 0.54)
    rag_cot_formal = sum(1 for _ in range(n) if rng.random() < 0.91)
    rag_cot_ungrounded = sum(1 for _ in range(n) if rng.random() < 0.43)
    hallucination_without_rag = sum(1 for _ in range(n) if rng.random() < 0.34)
    hallucination_with_rag = sum(1 for _ in range(n) if rng.random() < 0.08)

    return {
        "lab_id": "lab03",
        "topic": "Scaling, Retrieval-Augmented Generation, and the Jagged Frontier",
        "fundamental_limit": "boundary_constraint",
        "metrics": {
            "base_formal_accuracy_pct": float(base_formal),
            "rag_cot_formal_accuracy_pct": float(rag_cot_formal),
            "rag_cot_ungrounded_accuracy_pct": float(rag_cot_ungrounded),
            "jagged_frontier_gap_pct": float(rag_cot_formal - rag_cot_ungrounded),
            "hallucination_reduction_factor": round(hallucination_without_rag / max(1, hallucination_with_rag), 2),
        },
        "takeaway": f"Retrieval plus step-by-step reasoning lifted formal accuracy from {base_formal}% to {rag_cot_formal}% and cut hallucinations {round(hallucination_without_rag/max(1,hallucination_with_rag),2)}x, yet ungrounded accuracy stayed at {rag_cot_ungrounded}% (a {rag_cot_formal-rag_cot_ungrounded}% Jagged Frontier gap).",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
