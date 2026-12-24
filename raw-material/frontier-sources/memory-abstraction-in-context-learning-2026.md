# Frontier Source Brief 02: Ingredients of Intelligence: Key-Value Memory & Abstraction

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **oxford_anchor:** `Lecture 2: Ingredients of intelligence` (`https://humaninformationprocessing.com/teaching-aics/lecture2/`)
- **fundamental_limit:** `sample_support`

## Core Mechanism
- **What happens:** Transformer attention implements a fast key-value memory over recent tokens, mirroring hippocampal associative recall, while weight updates store slow statistical habits.
- **Why it works:** Matching new queries against stored key-value examples lets a model adapt to a new rule in seconds without altering billions of parameters.
- **Why it breaks (`sample_support`):** When a task falls far outside the distribution seen during pre-training, in-context examples stop generalizing and human-level sample efficiency disappears.
- **Disproof test:** Compare few-shot accuracy of in-context lookup against slow gradient fine-tuning on novel compositional tasks with only 3 examples.

## 3-Lens External Signal
- **Academia:** Summerfield & Stachenfeld (2026); Teyler & DiScenna (1986) hippocampal indexing; Gershman (2024); Whittington (2020); Chan (2022) data-distributional drivers of in-context learning.
- **Industrial Labs:** Brown (2020) few-shot prompting; Templeton (2024) sparse feature abstractions; Huh (2024) convergent representations across vision and language models.
- **Industry Production:** Production teams rely on context-window examples for rapid task switching, then distill stable high-volume workflows into fine-tuned weights to cut token cost.

## Gap Diagnosis
Transformers still need orders of magnitude more pre-training tokens than a human child before fast in-context adaptation emerges.
