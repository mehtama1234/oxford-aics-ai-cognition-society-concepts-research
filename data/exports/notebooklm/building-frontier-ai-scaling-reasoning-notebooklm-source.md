# oxford-aics-ai-cognition-society-concepts-research — Why can frontier AI solve Olympiad math yet still fail simple common-sense checks?

# Deep Survey 03: Building Frontier AI: Scaling, RAG, Reasoning & Jagged Frontier

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **fundamental_limit:** `boundary_constraint`
- **pinned_sources:** `raw-material/uploaded/oxford-hip-lab/lecture3.txt`, `raw-material/frontier-sources/frontier-scaling-reasoning-jagged-frontier-2026.md`

## 1. Plain-English Question
Why can frontier AI solve Olympiad math yet still fail simple common-sense checks?

## 2. What Happens
Modern AI stacks combine compute scaling laws, Retrieval-Augmented Generation (RAG), Chain-of-Thought (CoT) reasoning, and external tool scaffolds.

## 3. Why It Works
Spending compute on general search, external document retrieval, and step-by-step verification beats hand-coded heuristics on verifiable domains.

## 4. Why It Breaks (`boundary_constraint`)
Performance forms a Jagged Frontier: models excel inside verifiable training boundaries yet fail abruptly when memory consolidation, self-calibration, or physical embodiment is required.

## 5. Exact Disproof Test
Measure accuracy and calibration error across paired verifiable math tasks and out-of-distribution common-sense tasks under fixed compute.

## 6. Three-Lens Evidence Synthesis
- **Academia:** Sutton (2019) Bitter Lesson; Kaplan (2020) scaling laws; Lewis (2020) RAG; Wei (2022) Chain-of-Thought; ARC Prize Foundation (2026) fluid intelligence tests.
- **Industrial Labs:** Guo (2025) reinforcement-trained reasoning models; Kwa (2025) agentic task-horizon scaling; Botos (2026) and Mineault (2026) on missing consolidation and embodiment.
- **Industry Production:** Enterprise deployments wrap models in retrieval indexes and tool verifiers because raw ungrounded generation hallucinates private facts and silently fails edge cases.

## 7. Open Gap
Current architectures lack continual memory consolidation, reliable confidence calibration, and physical-world grounding.

---

# Why can frontier AI solve Olympiad math yet still fail simple common-sense checks?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** compute, search, steps, gaps

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why can frontier AI solve Olympiad math yet still fail simple common-sense checks?

Adding compute, document lookup, and step-by-step reasoning lifts scores on verifiable tasks. Yet models still fail abruptly outside those tested boundaries.

## 5-Rung Why-Ladder (Fundamental Limit: `boundary_constraint`)
1. **What changed:** Modern AI stacks combine compute scaling laws, Retrieval-Augmented Generation (RAG), Chain-of-Thought (CoT) reasoning, and external tool scaffolds.
2. **Why it helps:** Spending compute on general search, external document retrieval, and step-by-step verification beats hand-coded heuristics on verifiable domains.
3. **Why that matters:** High benchmark scores hide a Jagged Frontier where strong math coexists with simple common-sense mistakes.
4. **Simple picture:** A model checks retrieved documents and writes intermediate steps before answering, raising accuracy on checked tasks while missing unverified edge cases.
5. **What would disprove it:** Measure accuracy and calibration error across paired verifiable math tasks and out-of-distribution common-sense tasks under fixed compute.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** An engineering assistant writes a fast sorting routine yet miscounts how many files sit in a three-item folder.
- **Where the analogy breaks:** Passing hard exams does not mean the system has general common sense or continual life memory.
- **Boundary / counterexample:** Performance forms a Jagged Frontier: models excel inside verifiable training boundaries yet fail abruptly when memory consolidation, self-calibration, or physical embodiment is required.
- **Transfer puzzle:** An engineering assistant writes a fast sorting routine yet miscounts how many files sit in a three-item folder. *How would you test whether boundary_constraint is causing failure in this setting?*
  - *Strong answer:* Names the exact mechanism, links failure to boundary_constraint, and specifies a concrete disproof test.
  - *Common misconception:* Treats short-term benchmark speed or user approval as proof of lasting reliability or safety.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Jagged Frontier** (an uneven capability boundary where an AI excels at hard formal tasks yet fails simple nearby tasks)
- **Source:** `research/deep-surveys/building-frontier-ai-scaling-reasoning.md` (SHA-256: `7ad425682b262e0c…`)
- **What proof does not establish:** Pinned course lectures and lab simulations measure controlled mechanisms rather than predicting every future social outcome.
