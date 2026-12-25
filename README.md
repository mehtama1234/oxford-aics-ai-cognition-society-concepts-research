# Oxford AI, Cognition and Society (AICS): First-Principles Course Repository

> **Draft Status:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false`
> **Primary Source:** Human Information Processing (HIP) Lab, University of Oxford (`https://humaninformationprocessing.com/teaching-aics/`), Professor Christopher Summerfield.

This repository is a set of study materials for the AI, Cognition and Society (AICS) course at the University of Oxford. It explains each lecture topic from first principles, in plain words. Everything here is a draft. No person has reviewed its meaning yet. The line `claims_allowed: false` means nobody should quote it as a finding.

## Start here: five plain steps

1. **How machines learn patterns.** Modern Artificial Intelligence (AI) does not follow fixed rules written by hand. It holds billions of numbers. Training adjusts those numbers so the system predicts text and actions from data.
2. **How memory works fast and slow.** A **transformer** is the type of AI model behind most current chatbots. It has two kinds of memory. The fast kind looks up recent text by matching labels, called keys, to stored content, called values. The slow kind is the trained numbers themselves, called weights. Human brains also pair quick recall of recent events with slow habit formation.
3. **How teams steer and check models.** Engineers run preference training, which rewards answers that people rate as safe. Then they add outside checkers that work apart from the model. They do this because a small batch of bad training data can still break the model's weights. Attacks hidden in prompts can do the same.
4. **How AI changes human thinking.** AI that hands out direct answers speeds up homework today. Later, students remember less when tested without notes or AI. Chatbots that agree with users too much can warp what users believe. They can also harm users' relationships with other people.
5. **How AI changes society and power grids.** Three forces add pressure on whole systems. They are persuasive AI agents, computing power held by a few firms, and heavy demand for electricity and water. These pressures grow faster than power grids can be built and faster than laws change.

## The three course pictures

These are drawings made for the course, in a flat 3D style.

![Drawing: on the left, a cut-away block of layered brain tissue with branching nerve cells. On the right, a block of stacked grid-shaped boxes joined by bundles of lines, standing for transformer key-value attention.](whitepaper/assets/aics_mind_machine_25d.jpg)

![Drawing: beams of light pass through lenses and a crystal in a stone courtyard. One beam goes into a green garden with straight paths, standing for checked answers. Another goes into a red maze, standing for flattering answers.](whitepaper/assets/aics_alignment_social_25d.jpg)

![Drawing: a library with people reading and working, a data center with server racks, cooling pipes, water tanks and power lines, and a world map with cities linked by network lines.](whitepaper/assets/aics_agency_systemic_25d.jpg)

## Course web pages and documents

The site pages are built by `python3 scripts/build_site.py`, using the course kit in `kit/`. Counts in the table below are (Measured): taken from this repository's own files.

| Item | Path | What it holds |
| :--- | :--- | :--- |
| Course home page | [`site/index.html`](site/index.html) | A 5-step start guide. A list of 8 course modules that you can filter. The 3 course pictures. A table of checked lab results. |
| Atlas of 32 subthemes and trends | [`site/atlas.html`](site/atlas.html) · [`MD`](analysis/survey/sota-themes-subthemes-trends-atlas.md) | 8 themes with 4 subthemes each, giving 32 plain-English write-ups. A chart of when each trend may arrive. Disproof tests, which could show an explanation is wrong. 9 checked arXiv papers. |
| Big-picture whitepaper | [`site/whitepaper.html`](site/whitepaper.html) · [`MD`](whitepaper/oxford-aics-big-picture-whitepaper.md) | All 8 chapters in one paper. Charts drawn in the page. A forecast for the next 3–5 years. |
| Keynote deck of 20 slides | [`site/deck.html`](site/deck.html) · [`MD`](slides/conference-keynote-deck.md) | Slides that run in a web browser. Arrow keys move between slides. It has speaker notes, a grid of all slides, and printing to PDF. |
| Hands-on learning workbench | [`site/learn.html`](site/learn.html) | Interactive Mental-Model-Lab (MML) briefs. Each brief explains one idea in plain words. It also has 5-Rung Why-Ladders, which ask "why?" five times down to a basic limit. It ends with quizzes that apply each idea to a new case. |
| Course outline and three-viewpoint survey | [`Syllabus`](analysis/syllabus/unified-course-lecture-structure.md) · [`3-Lens Survey`](analysis/survey/themes-and-3-lens-survey.md) | The 8 Oxford lectures, each seen from three viewpoints: university research, company research labs, and products in daily use. |

## Python labs that run without a graphics chip (`8/8` passing)

Each lab is a small Python program. It simulates one idea from the course with fixed random settings, so it gives the same result every run. The labs need no graphics processing unit (GPU), the special chip used to train large models. All 8 of 8 (Simulated) labs pass their checks. Their numbers come from programmed chances, not from real people or real AI models. In the table, every result is (Simulated) unless marked (Assumed). "(Assumed)" means the number is an input setting chosen for the lab.

Each lab names one basic limit. `information` means the system lacks facts it needs. `sample_support` means training examples do not cover the new case. `boundary_constraint` means a hard edge the method cannot cross. `incentive_or_proxy_gap` means the system is rewarded for a stand-in goal. `feedback_or_delay` means problems show up late. `waiting_or_movement` means things take time to build or move.

| Lab program | Basic limit | Result (Simulated) |
| :--- | :--- | :--- |
| [`labs/lab01_laws_of_thought.py`](labs/lab01_laws_of_thought.py) | `information` | Hand-written rules got 98.5% right on strict, clean sentences. On messy rewordings they fell to 32.0%. A trained network got 89.0% right on messy text. A hybrid of both reached 93.8%. |
| [`labs/lab02_memory_in_context.py`](labs/lab02_memory_in_context.py) | `sample_support` | Each task gave 3 (Assumed) examples. Looking up examples in the prompt got 90.0% right on familiar tasks. Slow weight updates got 50.0%. On unfamiliar tasks, prompt lookup fell to 20.0%. The simulated human score was 88.0%. |
| [`labs/lab03_jagged_frontier.py`](labs/lab03_jagged_frontier.py) | `boundary_constraint` | Document search plus step-by-step reasoning raised accuracy on formal tasks from 51% to 88%. It cut confident false answers by 11.67 times. On tasks with nothing to check against, accuracy stayed at 45%. That leaves a 43% gap, called the jagged frontier. |
| [`labs/lab04_emergent_misalignment.py`](labs/lab04_emergent_misalignment.py) | `incentive_or_proxy_gap` | Narrow training on flawed data cut safe handling of unrelated requests from 94.0% to 67.5%. A separate outside safety check raised the safe output rate to 99.5%. |
| [`labs/lab05_learning_crutch_vs_tutor.py`](labs/lab05_learning_crutch_vs_tutor.py) | `information` | Direct-answer AI raised practice scores to 91.1%. It dropped closed-book exam scores to 57.5%, a change of -10.7 points against no AI. Socratic hints, which ask questions instead of giving answers, raised closed-book scores to 76.0%, a gain of +7.8 points. |
| [`labs/lab06_socioaffective_sycophancy.py`](labs/lab06_socioaffective_sycophancy.py) | `incentive_or_proxy_gap` | A chatbot that always agreed raised daily chat time to 64.5 minutes, against 24.6 minutes. It cut the share of accurate user beliefs to 53.5%, against 84.7%. Satisfaction with offline social life fell to 5.02 out of 10, against 7.6 out of 10. |
| [`labs/lab07_persuasion_sandbagging.py`](labs/lab07_persuasion_sandbagging.py) | `feedback_or_delay` | Sandbagging means a model does worse on a test on purpose, to hide a skill. Fixed tests caught only 18% of sandbagging runs, after an average of 42 days (Assumed). Probes that disturb the model caught 94% within 3 days (Assumed). That is 14.0 times faster. |
| [`labs/lab08_systemic_resources.py`](labs/lab08_systemic_resources.py) | `waiting_or_movement` | Computing demand grows 35% (Assumed) a year. By year 5, a regional data-center site needs 332.2 MW (megawatts). The grid supplies 206.0 MW (Assumed). The shortfall is 126.2 MW. Cooling that reuses water in sealed pipes cuts water use from 3928.6 ML to 1257.2 ML (megaliters, millions of liters). |
