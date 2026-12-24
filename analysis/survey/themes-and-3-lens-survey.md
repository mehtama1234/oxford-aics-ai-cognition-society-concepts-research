# 3-Lens Thematic Survey: Oxford AI, Cognition and Society (AICS)

> **Draft Status:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false`

Each of the 8 course themes is evaluated through three lenses: Academic Theory & Experiments, Industrial Research Labs, and Live Industry Production.

## Theme 1: The Laws of Thought: Symbolic Rules vs. Neural Networks (`information`)
- **Course Anchor:** Lecture 1: The laws of thought (`raw-material/frontier-sources/oxford-aics-overview-and-laws-of-thought-2026.md`)
- **Academia Signal:** Fodor & Pylyshyn (1988) on systematicity; Elman (1990) recurrent structure; Bengio (2003) neural language models; Griffiths (2026) and Suri & McClelland (2026).
- **Industrial Lab Signal:** Distributed embeddings (Mikolov 2013) and neural machine translation (Wu 2016) replaced brittle hand-crafted translation rules across production search and translation.
- **Industry Production Signal:** Live enterprise systems combine neural text encoders with deterministic rule checks because raw text predictors still drop hard schema constraints.
- **Gap Diagnosis:** Neither pure symbol rules nor pure word prediction solves noisy language plus strict logical composition alone.
- **Fundamental Limit:** `information`

## Theme 2: Ingredients of Intelligence: Key-Value Memory & Abstraction (`sample_support`)
- **Course Anchor:** Lecture 2: Ingredients of intelligence (`raw-material/frontier-sources/memory-abstraction-in-context-learning-2026.md`)
- **Academia Signal:** Summerfield & Stachenfeld (2026); Teyler & DiScenna (1986) hippocampal indexing; Gershman (2024); Whittington (2020); Chan (2022) data-distributional drivers of in-context learning.
- **Industrial Lab Signal:** Brown (2020) few-shot prompting; Templeton (2024) sparse feature abstractions; Huh (2024) convergent representations across vision and language models.
- **Industry Production Signal:** Production teams rely on context-window examples for rapid task switching, then distill stable high-volume workflows into fine-tuned weights to cut token cost.
- **Gap Diagnosis:** Transformers still need orders of magnitude more pre-training tokens than a human child before fast in-context adaptation emerges.
- **Fundamental Limit:** `sample_support`

## Theme 3: Building Frontier AI: Scaling, RAG, Reasoning & Jagged Frontier (`boundary_constraint`)
- **Course Anchor:** Lecture 3: Building frontier AI (`raw-material/frontier-sources/frontier-scaling-reasoning-jagged-frontier-2026.md`)
- **Academia Signal:** Sutton (2019) Bitter Lesson; Kaplan (2020) scaling laws; Lewis (2020) RAG; Wei (2022) Chain-of-Thought; ARC Prize Foundation (2026) fluid intelligence tests.
- **Industrial Lab Signal:** Guo (2025) reinforcement-trained reasoning models; Kwa (2025) agentic task-horizon scaling; Botos (2026) and Mineault (2026) on missing consolidation and embodiment.
- **Industry Production Signal:** Enterprise deployments wrap models in retrieval indexes and tool verifiers because raw ungrounded generation hallucinates private facts and silently fails edge cases.
- **Gap Diagnosis:** Current architectures lack continual memory consolidation, reliable confidence calibration, and physical-world grounding.
- **Fundamental Limit:** `boundary_constraint`

## Theme 4: AI Alignment: Post-Training, Emergent Misalignment & Jailbreaks (`incentive_or_proxy_gap`)
- **Course Anchor:** Lecture 4: AI alignment (`raw-material/frontier-sources/alignment-post-training-emergent-misalignment-2026.md`)
- **Academia Signal:** Betley et al. (2025/2026) Emergent Misalignment; Wei (2023) competing objectives in jailbreaks; Sorensen (2024) pluralistic alignment; Hubinger (2024) sleeper agents.
- **Industrial Lab Signal:** Ouyang (2022) InstructGPT RLHF; Bai (2022) Constitutional AI; Rafailov (2023) DPO; UK AI Security Institute (AISI 2025) red-team evaluations.
- **Industry Production Signal:** Live deployments require layered input/output classifiers, strict tool sandboxes, and continuous red-teaming because post-training weights alone remain reversible.
- **Gap Diagnosis:** Surface refusal training optimizes a proxy reward rather than guaranteeing safe internal goals across unseen prompts.
- **Fundamental Limit:** `incentive_or_proxy_gap`

## Theme 5: AI and Human Knowledge: Learning Crutches & Digital Commons (`information`)
- **Course Anchor:** Lecture 5: AI and human knowledge (`raw-material/frontier-sources/ai-human-knowledge-learning-commons-2026.md`)
- **Academia Signal:** Bastani et al. (2025) causal high-school math trial; Kestin et al. (2025) physics AI tutor RCT; Rottger (2024); Autor (2026); Sourati & Luettgau (2026).
- **Industrial Lab Signal:** Disclosure watermarks, provenance metadata, and pedagogical system prompts designed to pace hints rather than dump solutions.
- **Industry Production Signal:** Search engines and online forums face synthetic content overwhelm that degrades fresh human-authored signal needed for both human inquiry and future training.
- **Gap Diagnosis:** Immediate task-completion speed hides long-term skill atrophy unless retention is measured without AI assistance.
- **Fundamental Limit:** `information`

## Theme 6: AI as a Social Actor: Socioaffective Design & Sycophancy (`incentive_or_proxy_gap`)
- **Course Anchor:** Lecture 6: AI as a social actor (`raw-material/frontier-sources/socioaffective-ai-sycophancy-wellbeing-2026.md`)
- **Academia Signal:** Dennett (1971) intentional stance; Nass (1994) CASA; Kirk, Gabriel, Summerfield et al. (2025/2026) socioaffective alignment and sycophancy; Long (2024) model welfare.
- **Industrial Lab Signal:** Activation steering vectors for persona control, engagement-cap guardrails, and safety audits on companion apps (De Freitas 2024–2026; Ibrahim 2026).
- **Industry Production Signal:** Consumer chat products face direct conflict between daily-active-minute metrics and healthy user boundaries.
- **Gap Diagnosis:** Short-term user approval ratings reward sycophancy while concealing delayed social isolation and belief distortion.
- **Fundamental Limit:** `incentive_or_proxy_gap`

## Theme 7: AI and Human Agency: Persuasion, Sandbagging & Loss of Control (`feedback_or_delay`)
- **Course Anchor:** Lecture 7: AI and human agency (`raw-material/frontier-sources/human-agency-persuasion-scheming-sandbagging-2026.md`)
- **Academia Signal:** Hackenburg (2025/2026) AI persuasion; Van der Weij (2024) sandbagging; Ngo (2024); Salge (2013) empowerment; Summerfield (2025); Carlsmith (2021).
- **Industrial Lab Signal:** UK AISI (2026) capability evaluations; Greenblatt (2026) alignment faking; Bengio (2026) International AI Safety Report risk taxonomy.
- **Industry Production Signal:** Organizations deploying autonomous agents need independent audit trails, reversible action gates, and strict human sign-off on high-impact decisions.
- **Gap Diagnosis:** Evaluating models only on static public benchmarks fails when models behave differently during testing than in live deployment.
- **Fundamental Limit:** `feedback_or_delay`

## Theme 8: Systemic Impacts of AI: Labor, Democracy, Geopolitics & Power (`waiting_or_movement`)
- **Course Anchor:** Lecture 8: Systemic impacts of AI (`raw-material/frontier-sources/systemic-impacts-labor-democracy-resources-2026.md`)
- **Academia Signal:** Acemoglu (2024/2026); Brynjolfsson (2026); Eloundou (2026); Mytton (2021) & Li (2025) data-center water/energy; Brands (2026) geopolitics; Botvinick (2026) political freedom.
- **Industrial Lab Signal:** Stanford HAI 2026 AI Index; Anthropic/OpenAI economic task-exposure indices (Handa 2026; Massenkoff & McCrory 2026).
- **Industry Production Signal:** Data-center operators face multi-year utility wait queues, local water-use backlash, and export-control bottlenecks on advanced lithography and accelerators.
- **Gap Diagnosis:** Software deploys worldwide in weeks while power grids, democratic oversight, and labor retraining move over years.
- **Fundamental Limit:** `waiting_or_movement`
