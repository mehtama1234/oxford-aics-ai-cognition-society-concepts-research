# Frontier Source Brief 03: Building Frontier AI: Scaling, RAG, Reasoning & Jagged Frontier

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **oxford_anchor:** `Lecture 3: Building frontier AI` (`https://humaninformationprocessing.com/teaching-aics/lecture3/`)
- **fundamental_limit:** `boundary_constraint`

## Core Mechanism
- **What happens:** Modern AI stacks combine compute scaling laws, Retrieval-Augmented Generation (RAG), Chain-of-Thought (CoT) reasoning, and external tool scaffolds.
- **Why it works:** Spending compute on general search, external document retrieval, and step-by-step verification beats hand-coded heuristics on verifiable domains.
- **Why it breaks (`boundary_constraint`):** Performance forms a Jagged Frontier: models excel inside verifiable training boundaries yet fail abruptly when memory consolidation, self-calibration, or physical embodiment is required.
- **Disproof test:** Measure accuracy and calibration error across paired verifiable math tasks and out-of-distribution common-sense tasks under fixed compute.

## 3-Lens External Signal
- **Academia:** Sutton (2019) Bitter Lesson; Kaplan (2020) scaling laws; Lewis (2020) RAG; Wei (2022) Chain-of-Thought; ARC Prize Foundation (2026) fluid intelligence tests.
- **Industrial Labs:** Guo (2025) reinforcement-trained reasoning models; Kwa (2025) agentic task-horizon scaling; Botos (2026) and Mineault (2026) on missing consolidation and embodiment.
- **Industry Production:** Enterprise deployments wrap models in retrieval indexes and tool verifiers because raw ungrounded generation hallucinates private facts and silently fails edge cases.

## Gap Diagnosis
Current architectures lack continual memory consolidation, reliable confidence calibration, and physical-world grounding.
