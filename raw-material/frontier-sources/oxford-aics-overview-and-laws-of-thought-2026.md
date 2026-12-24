# Frontier Source Brief 01: The Laws of Thought: Symbolic Rules vs. Neural Networks

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **oxford_anchor:** `Lecture 1: The laws of thought` (`https://humaninformationprocessing.com/teaching-aics/lecture1/`)
- **fundamental_limit:** `information`

## Core Mechanism
- **What happens:** Early thinkers from Leibniz and Boole to symbolic AI engineers wrote explicit logic rules, while connectionists trained layered numeric networks to predict words from data.
- **Why it works:** Distributed numeric representations capture fuzzy word meaning, context, and rare phrasing that fixed grammar trees fail to enumerate.
- **Why it breaks (`information`):** Pure pattern prediction lacks built-in logical guarantees, so networks can violate simple compositional rules when phrasing shifts outside training text.
- **Disproof test:** Test both a symbolic parser and a neural classifier on clean nested logic versus noisy real-world paraphrases and compare exact accuracy.

## 3-Lens External Signal
- **Academia:** Fodor & Pylyshyn (1988) on systematicity; Elman (1990) recurrent structure; Bengio (2003) neural language models; Griffiths (2026) and Suri & McClelland (2026).
- **Industrial Labs:** Distributed embeddings (Mikolov 2013) and neural machine translation (Wu 2016) replaced brittle hand-crafted translation rules across production search and translation.
- **Industry Production:** Live enterprise systems combine neural text encoders with deterministic rule checks because raw text predictors still drop hard schema constraints.

## Gap Diagnosis
Neither pure symbol rules nor pure word prediction solves noisy language plus strict logical composition alone.
