# Why can frontier AI solve Olympiad math yet still fail simple common-sense checks? — Clean Companion Writeup

> **Domain:** `oxford-aics-ai-cognition-society-concepts-research` · **Fundamental Limit:** `boundary_constraint` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why can frontier AI solve Olympiad math yet still fail simple common-sense checks?

Adding compute, document lookup, and step-by-step reasoning lifts scores on verifiable tasks. Yet models still fail abruptly outside those tested boundaries.

## 2. 5-Rung Why-Ladder
1. **What changed:** Modern AI stacks combine compute scaling laws, Retrieval-Augmented Generation (RAG), Chain-of-Thought (CoT) reasoning, and external tool scaffolds.
2. **Why it helps:** Spending compute on general search, external document retrieval, and step-by-step verification beats hand-coded heuristics on verifiable domains.
3. **Why that matters:** High benchmark scores hide a Jagged Frontier where strong math coexists with simple common-sense mistakes.
4. **Simple picture:** A model checks retrieved documents and writes intermediate steps before answering, raising accuracy on checked tasks while missing unverified edge cases.
5. **What would disprove it:** Measure accuracy and calibration error across paired verifiable math tasks and out-of-distribution common-sense tasks under fixed compute.

## 3. Analogy & Where It Breaks
- **Familiar example:** An engineering assistant writes a fast sorting routine yet miscounts how many files sit in a three-item folder.
- **Where it breaks:** Passing hard exams does not mean the system has general common sense or continual life memory.

## 4. Active-Recall Transfer Check
- **Scenario:** An engineering assistant writes a fast sorting routine yet miscounts how many files sit in a three-item folder.
- **Question:** *How would you test whether boundary_constraint is causing failure in this setting?*
- **Strong answer:** Names the exact mechanism, links failure to boundary_constraint, and specifies a concrete disproof test.
- **Common misconception:** Treats short-term benchmark speed or user approval as proof of lasting reliability or safety.
