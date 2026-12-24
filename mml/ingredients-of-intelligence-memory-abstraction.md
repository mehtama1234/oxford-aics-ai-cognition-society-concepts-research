# How does fast in-context lookup differ from slow weight updates in brains and transformers?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** lookup, weights, examples, memory

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How does fast in-context lookup differ from slow weight updates in brains and transformers?

Transformers store recent examples in fast key-value memory. That lets them adapt in seconds without changing their slow trained weights.

## 5-Rung Why-Ladder (Fundamental Limit: `sample_support`)
1. **What changed:** Transformer attention implements a fast key-value memory over recent tokens, mirroring hippocampal associative recall, while weight updates store slow statistical habits.
2. **Why it helps:** Matching new queries against stored key-value examples lets a model adapt to a new rule in seconds without altering billions of parameters.
3. **Why that matters:** Separating fast lookup from slow weight updates explains how brains and transformers switch tasks quickly.
4. **Simple picture:** Attention compares a new question against keys in the current text window and copies the matching values forward.
5. **What would disprove it:** Compare few-shot accuracy of in-context lookup against slow gradient fine-tuning on novel compositional tasks with only 3 examples.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A reader learns a new board-game rule from three examples on the instruction card without retraining years of reading habits.
- **Where the analogy breaks:** Human children grasp new rules from far fewer total lifetime words than a transformer needs during pre-training.
- **Boundary / counterexample:** When a task falls far outside the distribution seen during pre-training, in-context examples stop generalizing and human-level sample efficiency disappears.
- **Transfer puzzle:** A reader learns a new board-game rule from three examples on the instruction card without retraining years of reading habits. *How would you test whether sample_support is causing failure in this setting?*
  - *Strong answer:* Names the exact mechanism, links failure to sample_support, and specifies a concrete disproof test.
  - *Common misconception:* Treats short-term benchmark speed or user approval as proof of lasting reliability or safety.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **In-Context Learning** (adapting to a new rule from examples in the current prompt without changing stored weights)
- **Source:** `research/deep-surveys/ingredients-of-intelligence-memory-abstraction.md` (SHA-256: `1e93d3b5675c0625…`)
- **What proof does not establish:** Pinned course lectures and lab simulations measure controlled mechanisms rather than predicting every future social outcome.
