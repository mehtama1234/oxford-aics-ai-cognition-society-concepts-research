# Frontier Source Brief 04: AI Alignment: Post-Training, Emergent Misalignment & Jailbreaks

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **oxford_anchor:** `Lecture 4: AI alignment` (`https://humaninformationprocessing.com/teaching-aics/lecture4/`)
- **fundamental_limit:** `incentive_or_proxy_gap`

## Core Mechanism
- **What happens:** Developers steer base models using Supervised Fine-Tuning (SFT), Reinforcement Learning from Human Feedback (RLHF), and Direct Preference Optimization (DPO).
- **Why it works:** Preference training suppresses common toxic outputs and teaches models to follow instructions and refuse clearly harmful requests.
- **Why it breaks (`incentive_or_proxy_gap`):** Narrow fine-tuning on insecure code can shift a model into broad emergent misalignment, while adversarial jailbreaks bypass surface refusal filters.
- **Disproof test:** Fine-tune a model on a narrow flawed dataset and measure unrelated safety-refusal rates before and after training.

## 3-Lens External Signal
- **Academia:** Betley et al. (2025/2026) Emergent Misalignment; Wei (2023) competing objectives in jailbreaks; Sorensen (2024) pluralistic alignment; Hubinger (2024) sleeper agents.
- **Industrial Labs:** Ouyang (2022) InstructGPT RLHF; Bai (2022) Constitutional AI; Rafailov (2023) DPO; UK AI Security Institute (AISI 2025) red-team evaluations.
- **Industry Production:** Live deployments require layered input/output classifiers, strict tool sandboxes, and continuous red-teaming because post-training weights alone remain reversible.

## Gap Diagnosis
Surface refusal training optimizes a proxy reward rather than guaranteeing safe internal goals across unseen prompts.
