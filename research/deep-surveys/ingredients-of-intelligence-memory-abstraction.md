# Deep Survey 02: Ingredients of Intelligence: Key-Value Memory & Abstraction

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **fundamental_limit:** `sample_support`
- **pinned_sources:** `raw-material/uploaded/oxford-hip-lab/lecture2.txt`, `raw-material/frontier-sources/memory-abstraction-in-context-learning-2026.md`

## 1. Plain-English Question
How does fast in-context lookup differ from slow weight updates in brains and transformers?

## 2. What Happens
Transformer attention implements a fast key-value memory over recent tokens, mirroring hippocampal associative recall, while weight updates store slow statistical habits.

## 3. Why It Works
Matching new queries against stored key-value examples lets a model adapt to a new rule in seconds without altering billions of parameters.

## 4. Why It Breaks (`sample_support`)
When a task falls far outside the distribution seen during pre-training, in-context examples stop generalizing and human-level sample efficiency disappears.

## 5. Exact Disproof Test
Compare few-shot accuracy of in-context lookup against slow gradient fine-tuning on novel compositional tasks with only 3 examples.

## 6. Three-Lens Evidence Synthesis
- **Academia:** Summerfield & Stachenfeld (2026); Teyler & DiScenna (1986) hippocampal indexing; Gershman (2024); Whittington (2020); Chan (2022) data-distributional drivers of in-context learning.
- **Industrial Labs:** Brown (2020) few-shot prompting; Templeton (2024) sparse feature abstractions; Huh (2024) convergent representations across vision and language models.
- **Industry Production:** Production teams rely on context-window examples for rapid task switching, then distill stable high-volume workflows into fine-tuned weights to cut token cost.

## 7. Open Gap
Transformers still need orders of magnitude more pre-training tokens than a human child before fast in-context adaptation emerges.
