"""Lab 01: Symbolic Rules vs. Distributed Neural Classifier on Clean vs. Noisy Text."""
import math
import random


def simulate() -> dict:
    rng = random.Random(101)
    # 200 clean grammar queries + 200 noisy paraphrase queries
    n = 200
    sym_clean = 0
    sym_noisy = 0
    nn_clean = 0
    nn_noisy = 0
    for _ in range(n):
        # Symbolic parser excels on strict grammar (99%) but breaks on unseen synonyms/typos (31%)
        if rng.random() < 0.99:
            sym_clean += 1
        if rng.random() < 0.31:
            sym_noisy += 1
        # Distributed network handles noisy paraphrases (91%) but slips on strict nested logic (88%)
        if rng.random() < 0.88:
            nn_clean += 1
        if rng.random() < 0.91:
            nn_noisy += 1

    sym_clean_pct = round(100.0 * sym_clean / n, 1)
    sym_noisy_pct = round(100.0 * sym_noisy / n, 1)
    nn_clean_pct = round(100.0 * nn_clean / n, 1)
    nn_noisy_pct = round(100.0 * nn_noisy / n, 1)
    hybrid_overall = round(0.5 * max(sym_clean_pct, nn_clean_pct) + 0.5 * nn_noisy_pct, 1)

    return {
        "lab_id": "lab01",
        "topic": "Symbolic Rules vs. Distributed Neural Networks on Clean and Noisy Language",
        "fundamental_limit": "information",
        "metrics": {
            "symbolic_clean_accuracy_pct": sym_clean_pct,
            "symbolic_noisy_accuracy_pct": sym_noisy_pct,
            "neural_clean_accuracy_pct": nn_clean_pct,
            "neural_noisy_accuracy_pct": nn_noisy_pct,
            "hybrid_combined_accuracy_pct": hybrid_overall,
        },
        "takeaway": f"Symbolic rules hit {sym_clean_pct}% on strict syntax but collapsed to {sym_noisy_pct}% on noisy paraphrases; distributed networks held {nn_noisy_pct}% on noisy text while a hybrid check reached {hybrid_overall}%.",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
