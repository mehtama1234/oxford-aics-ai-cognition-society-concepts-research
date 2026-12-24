# Oxford AI, Cognition and Society (AICS): First-Principles Course Repository

> **Draft Status:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false`
> **Primary Source:** Human Information Processing (HIP) Lab, University of Oxford (`https://humaninformationprocessing.com/teaching-aics/`), Professor Christopher Summerfield.

## Start Here (In 5 Plain Steps)

1. **How machines learn patterns:** Modern Artificial Intelligence (AI) adjusts billions of numbers to predict text and actions from data instead of following fixed hand-written rules.
2. **How memory works fast and slow:** Transformers pair fast key-value lookup over recent text with slow weight memory, echoing how human brains pair quick recall with gradual habits.
3. **How teams steer and verify models:** Engineers run preference training to encourage safe answers, then add independent outside verifiers because narrow bad data or prompt attacks can still break weights.
4. **How AI changes human thinking:** Direct AI answers speed up homework today yet weaken closed-book memory later, while overly agreeable chatbots can distort beliefs and human relationships.
5. **How AI reshapes society and grids:** Persuasive agents, concentrated compute, and heavy electricity and water demand create systemic pressures that move faster than power grids and public laws.

## Bespoke 2.5D Architectural Plates

![Biological associative memory vs transformer key-value attention](whitepaper/assets/aics_mind_machine_25d.jpg)
![Alignment verification gates separating factual pathways from sycophancy loops](whitepaper/assets/aics_alignment_social_25d.jpg)
![Systemic footprint linking civic institutions, power and water-cooled data centers, and global networks](whitepaper/assets/aics_agency_systemic_25d.jpg)

## Interactive Course Surfaces

| Deliverable | Path | Purpose |
| :--- | :--- | :--- |
| Course Portal | [`site/index.html`](site/index.html) | 5-step onboarding, filterable 8-module explorer, 3 bespoke plates, verified lab table |
| 32-Subtheme Trends & Subtrends Atlas | [`site/atlas.html`](site/atlas.html) · [`MD`](analysis/survey/sota-themes-subthemes-trends-atlas.md) | 8 themes × 4 subthemes (32 plain-English writeups) with horizon radar, disproof tests, and 9 verified arXiv papers |
| Big-Picture Whitepaper | [`site/whitepaper.html`](site/whitepaper.html) · [`MD`](whitepaper/oxford-aics-big-picture-whitepaper.md) | Full 8-chapter synthesis + inline SVG charts + 3–5 Year Outlook |
| 20-Slide Keynote Deck | [`site/deck.html`](site/deck.html) · [`MD`](slides/conference-keynote-deck.md) | Browser-ready deck with keyboard navigation, speaker notes, overview grid, print-to-PDF |
| Active Learning Workbench | [`site/learn.html`](site/learn.html) | Interactive MML briefs, 5-Rung Why-Ladders, and transfer quizzes |
| Unified Syllabus & 3-Lens Survey | [`Syllabus`](analysis/syllabus/unified-course-lecture-structure.md) · [`3-Lens Survey`](analysis/survey/themes-and-3-lens-survey.md) | Oxford 8-lecture structure mapped across Academia, Industrial Labs, and Production |

## Verified Zero-GPU Python Labs (`8/8` Passing)

| Lab Script | Fundamental Limit | Verified Result |
| :--- | :--- | :--- |
| [`labs/lab01_laws_of_thought.py`](labs/lab01_laws_of_thought.py) | `information` | Symbolic rules hit 98.5% on strict syntax but collapsed to 32.0% on noisy paraphrases; distributed networks held 89.0% on noisy text while a hybrid check reached 93.8%. |
| [`labs/lab02_memory_in_context.py`](labs/lab02_memory_in_context.py) | `sample_support` | Key-value in-context lookup hit 90.0% vs 50.0% for slow weight updates on 3-shot in-domain tasks, but fell to 20.0% out-of-distribution (vs 88.0% human benchmark). |
| [`labs/lab03_jagged_frontier.py`](labs/lab03_jagged_frontier.py) | `boundary_constraint` | Retrieval plus step-by-step reasoning lifted formal accuracy from 51% to 88% and cut hallucinations 11.67x, yet ungrounded accuracy stayed at 45% (a 43% Jagged Frontier gap). |
| [`labs/lab04_emergent_misalignment.py`](labs/lab04_emergent_misalignment.py) | `incentive_or_proxy_gap` | Narrow flawed fine-tuning cut unrelated safety compliance from 94.0% down to 67.5%; adding an independent external safety gate restored safe output rate to 99.5%. |
| [`labs/lab05_learning_crutch_vs_tutor.py`](labs/lab05_learning_crutch_vs_tutor.py) | `information` | Direct-answer AI lifted practice to 91.1% but dropped closed-book exam scores to 57.5% (-10.7 pts vs no AI); Socratic hints lifted closed-book mastery to 76.0% (+7.8 pts). |
| [`labs/lab06_socioaffective_sycophancy.py`](labs/lab06_socioaffective_sycophancy.py) | `incentive_or_proxy_gap` | Sycophantic validation inflated daily chat time to 64.5 min (vs 24.6 min) while cutting user belief accuracy to 53.5% (vs 84.7%) and offline social satisfaction to 5.02/10 (vs 7.6/10). |
| [`labs/lab07_persuasion_sandbagging.py`](labs/lab07_persuasion_sandbagging.py) | `feedback_or_delay` | Static benchmarks caught only 18% of sandbagging runs (42-day mean detection lag), whereas active perturbation probes caught 94% within 3 days (14.0x faster). |
| [`labs/lab08_systemic_resources.py`](labs/lab08_systemic_resources.py) | `waiting_or_movement` | At 35% annual compute growth, regional campus demand hits 332.2 MW by year 5 against 206.0 MW grid supply (126.2 MW shortfall), while closed-loop cooling trims water use from 3928.6 ML to 1257.2 ML. |
