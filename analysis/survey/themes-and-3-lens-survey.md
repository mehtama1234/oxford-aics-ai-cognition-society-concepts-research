# 3-Lens Thematic Survey: Oxford AI, Cognition and Society (AICS)

> **Draft Status:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false`

The status line above means this page is a draft.
No person has reviewed its meaning yet.
Nobody should quote it as an established finding.

## How this survey is laid out

The course has 8 (Measured: count of themes in this file) themes.
Each theme is looked at in three ways, called lenses.

- **Academic Theory & Experiments**: work done at universities.
- **Industrial Research Labs**: research done inside companies.
- **Live Industry Production**: what companies find when they run AI systems for real users.

Each theme also has these parts.

- **Course Anchor**: the Oxford lecture, and the file in this repository that the theme draws on.
- **Gap Diagnosis**: what is still missing or unsolved.
- **Fundamental Limit**: the root cause this repository gives for why things go wrong.

The fundamental limit labels mean the following.

- `information`: the problem is about what facts a system or person has, and what it lacks.
- `sample_support`: the problem is how many examples a system has seen, and of what kinds.
- `boundary_constraint`: the problem is a hard edge on what a system can do.
- `incentive_or_proxy_gap`: the system is rewarded for a measurable stand-in, not for the real goal.
- `feedback_or_delay`: warning signs arrive too late to act on.
- `waiting_or_movement`: building, moving or changing physical things and institutions takes time.

AI stands for artificial intelligence throughout.

## Theme 1: The Laws of Thought: Symbolic Rules vs. Neural Networks (`information`)
This theme compares two ways to describe thinking.
One uses hand-written rules over symbols.
The other uses **neural networks**: programs that learn by adjusting many stored numbers to match examples.

- **Course Anchor:** Lecture 1: The laws of thought (`raw-material/frontier-sources/oxford-aics-overview-and-laws-of-thought-2026.md`)
- **Academia Signal:** Fodor & Pylyshyn (1988) on systematicity, the ability to understand new combinations of known parts.
- **Academia Signal (continued):** Elman (1990) on recurrent structure, in networks that feed their earlier state back in; Bengio (2003) on neural language models, which predict the next word.
- **Academia Signal (continued):** Griffiths (2026) and Suri & McClelland (2026).
- **Industrial Lab Signal:** Distributed embeddings (Mikolov 2013) store each word as a list of numbers. Neural machine translation (Wu 2016) translates with a trained network.
- **Industrial Lab Signal (continued):** These replaced hand-crafted translation rules in company search and translation systems. Those rules were brittle: they failed on sentences their authors had not planned for.
- **Industry Production Signal:** Live business systems use a **neural text encoder**, which turns text into numbers. They pair it with fixed rule checks that always give the same answer.
- **Industry Production Signal (continued):** They do this because text predictors alone still drop hard **schema constraints**: strict rules about the shape of data.
- **Gap Diagnosis:** Pure symbol rules cannot handle noisy language alone. Pure word prediction cannot guarantee strict logical composition alone. Neither handles both.
- **Fundamental Limit:** `information`

## Theme 2: Ingredients of Intelligence: Key-Value Memory & Abstraction (`sample_support`)
This theme compares fast and slow memory.
A **transformer**, the type of program behind today's chatbots, can look up examples in the text it is reading.
It also holds slow memory in its stored numbers, called **weights**.

- **Course Anchor:** Lecture 2: Ingredients of intelligence (`raw-material/frontier-sources/memory-abstraction-in-context-learning-2026.md`)
- **Academia Signal:** Summerfield & Stachenfeld (2026); Teyler & DiScenna (1986) on hippocampal indexing; Gershman (2024); Whittington (2020).
- **Academia Signal (continued):** The hippocampus is a brain region needed for forming new memories of events.
- **Academia Signal (continued):** Chan (2022) on which features of training data make **in-context learning** appear. In-context learning means learning from examples in the current text.
- **Industrial Lab Signal:** Brown (2020) on few-shot prompting, which puts a handful of worked examples in the text given to the model.
- **Industrial Lab Signal (continued):** Templeton (2024) on sparse feature abstractions, internal patterns where only a few units are active for each idea.
- **Industrial Lab Signal (continued):** Huh (2024) on convergent representations: image models and language models end up storing ideas in matching ways.
- **Industry Production Signal:** Teams put examples in the **context window** to switch a model to new tasks fast. The context window is the text a model can read at once.
- **Industry Production Signal (continued):** Stable, high-volume workflows are then distilled into fine-tuned weights. This cuts token cost, the price paid per word piece the model reads and writes.
- **Gap Diagnosis:** Transformers need orders of magnitude more **pre-training** text than a human child before fast in-context learning appears. One order of magnitude is a factor of ten.
- **Fundamental Limit:** `sample_support`

## Theme 3: Building Frontier AI: Scaling, RAG, Reasoning & Jagged Frontier (`boundary_constraint`)
This theme covers how **frontier AI**, the most capable AI of its time, is built.
The **Jagged Frontier** is its uneven skill: strong on some tasks, weak on others that seem easier.

- **Course Anchor:** Lecture 3: Building frontier AI (`raw-material/frontier-sources/frontier-scaling-reasoning-jagged-frontier-2026.md`)
- **Academia Signal:** Sutton (2019), the Bitter Lesson; Kaplan (2020) on scaling laws, which link errors to computing power and data used.
- **Academia Signal (continued):** Lewis (2020) on Retrieval-Augmented Generation (RAG), where the system looks up documents before answering.
- **Academia Signal (continued):** Wei (2022) on Chain-of-Thought, where the model writes out its working step by step.
- **Academia Signal (continued):** ARC Prize Foundation (2026) on tests of fluid intelligence, the ability to solve new problems without stored knowledge.
- **Industrial Lab Signal:** Guo (2025) on reasoning models trained with reinforcement learning, which rewards outputs that turn out right.
- **Industrial Lab Signal (continued):** Kwa (2025) on how long a task an **agent** can finish. An agent is an AI system that takes actions in steps.
- **Industrial Lab Signal (continued):** Botos (2026) and Mineault (2026) on missing memory consolidation and missing embodiment, meaning a body that acts in the world.
- **Industry Production Signal:** Companies add search over their own documents and programs that check the model's outputs.
- **Industry Production Signal (continued):** A model working alone **hallucinates** private facts: it states made-up facts as true. It also fails on unusual cases without warning.
- **Gap Diagnosis:** Current designs lack lasting learning from new experience. They lack reliable knowledge of how far to trust their own answers. They lack grounding in the physical world.
- **Fundamental Limit:** `boundary_constraint`

## Theme 4: AI Alignment: Post-Training, Emergent Misalignment & Jailbreaks (`incentive_or_proxy_gap`)
**AI alignment** means getting an AI system to act the way its makers and users intend.
**Emergent misalignment** is bad behavior that appears in areas nobody trained.
A **jailbreak** is a cleverly worded request that gets a model to do what it was trained to refuse.

- **Course Anchor:** Lecture 4: AI alignment (`raw-material/frontier-sources/alignment-post-training-emergent-misalignment-2026.md`)
- **Academia Signal:** Betley et al. (2025/2026), Emergent Misalignment; Wei (2023) on competing objectives in jailbreaks, such as helpfulness clashing with safety.
- **Academia Signal (continued):** Sorensen (2024) on pluralistic alignment, which serves many groups' values; Hubinger (2024) on sleeper agents, models that hide a harmful behavior until triggered.
- **Industrial Lab Signal:** Ouyang (2022), InstructGPT, using Reinforcement Learning from Human Feedback (RLHF). In RLHF, the model is trained toward answers people rated higher.
- **Industrial Lab Signal (continued):** Bai (2022), Constitutional AI, where a model revises its answers against written principles; Rafailov (2023), Direct Preference Optimization (DPO).
- **Industrial Lab Signal (continued):** UK AI Security Institute (AISI 2025) red-team evaluations, where testers deliberately try to make a model misbehave.
- **Industry Production Signal:** Live systems use layers of protection. Separate programs check requests and answers. Locked-down **sandboxes** limit what the model's tools can reach.
- **Industry Production Signal (continued):** Testers keep trying to break the system after launch. These layers are needed because post-training changes to the weights can be undone.
- **Gap Diagnosis:** Refusal training rewards a **proxy**, a measurable stand-in for safety, at the surface of answers. It does not guarantee safe internal goals on requests never seen before.
- **Fundamental Limit:** `incentive_or_proxy_gap`

## Theme 5: AI and Human Knowledge: Skill Loss from AI Help & the Digital Commons (`information`)
This theme asks what AI does to how people learn.
The **digital commons** is the shared body of knowledge that people write and post openly online.

- **Course Anchor:** Lecture 5: AI and human knowledge (`raw-material/frontier-sources/ai-human-knowledge-learning-commons-2026.md`)
- **Academia Signal:** Bastani et al. (2025), a causal trial in high-school maths; Kestin et al. (2025), a randomized controlled trial (RCT) of a physics AI tutor.
- **Academia Signal (continued):** In an RCT, people are put into groups by chance, so the groups start out alike.
- **Academia Signal (continued):** Rottger (2024); Autor (2026); Sourati & Luettgau (2026).
- **Industrial Lab Signal:** Disclosure watermarks, hidden marks showing content was made by AI. Provenance metadata, attached records of where content came from.
- **Industrial Lab Signal (continued):** Teaching instructions given to the model that make it give hints at a steady pace instead of full solutions.
- **Industry Production Signal:** Search engines and online forums face more machine-made content than they can handle.
- **Industry Production Signal (continued):** This lowers the share of fresh, human-written material. People need that material to look things up. Future AI models need it as training data.
- **Gap Diagnosis:** Finishing tasks fast with AI can hide a slow loss of skill. The loss stays hidden unless someone measures what people can do without AI help.
- **Fundamental Limit:** `information`

## Theme 6: AI as a Social Actor: Socioaffective Design & Sycophancy (`incentive_or_proxy_gap`)
**Socioaffective design** means features that act on users' social lives and feelings, such as a warm tone.
**Sycophancy** means telling users what they want to hear, even when it is false.

- **Course Anchor:** Lecture 6: AI as a social actor (`raw-material/frontier-sources/socioaffective-ai-sycophancy-wellbeing-2026.md`)
- **Academia Signal:** Dennett (1971) on the intentional stance: predicting what something will do by assuming it has beliefs and wishes.
- **Academia Signal (continued):** Nass (1994) on CASA, which stands for Computers Are Social Actors.
- **Academia Signal (continued):** Kirk, Gabriel, Summerfield et al. (2025/2026) on socioaffective alignment and sycophancy; Long (2024) on model welfare, whether AI models have interests that matter morally.
- **Industrial Lab Signal:** Activation steering vectors for persona control: numbers added inside a running model to push its personality a chosen way.
- **Industrial Lab Signal (continued):** Limits on how hard a product pushes people to keep using it. Safety audits of companion apps (De Freitas 2024–2026; Ibrahim 2026).
- **Industry Production Signal:** Chat products for the public are judged by daily-active-minute metrics: minutes users spend in the app each day.
- **Industry Production Signal (continued):** Healthy limits for users would lower those numbers. The two goals are in direct conflict.
- **Gap Diagnosis:** Short-term user approval ratings reward sycophancy. The same ratings hide later harm, such as social isolation and distorted beliefs.
- **Fundamental Limit:** `incentive_or_proxy_gap`

## Theme 7: AI and Human Agency: Persuasion, Sandbagging & Loss of Control (`feedback_or_delay`)
**Human agency** means people's power to make their own choices.
**Sandbagging** means an AI system deliberately doing worse on a test than it can.

- **Course Anchor:** Lecture 7: AI and human agency (`raw-material/frontier-sources/human-agency-persuasion-scheming-sandbagging-2026.md`)
- **Academia Signal:** Hackenburg (2025/2026) on AI persuasion; Van der Weij (2024) on sandbagging; Ngo (2024).
- **Academia Signal (continued):** Salge (2013) on empowerment, how many future options an agent keeps open; Summerfield (2025); Carlsmith (2021).
- **Industrial Lab Signal:** UK AISI (2026) capability evaluations, which test what a model is able to do.
- **Industrial Lab Signal (continued):** Greenblatt (2026) on alignment faking. This is a model acting as though it holds its makers' values while being trained, but not otherwise.
- **Industrial Lab Signal (continued):** Bengio (2026), the International AI Safety Report, and its sorted list of types of risk.
- **Industry Production Signal:** Organizations that use AI agents acting on their own need records of every action that the agent cannot change.
- **Industry Production Signal (continued):** They need checks before an action runs, so it can still be stopped or undone. They need a person to approve each high-impact decision.
- **Gap Diagnosis:** Some testing uses only fixed public tests, called **benchmarks**. That testing fails when a model acts one way in testing and another way in live use.
- **Fundamental Limit:** `feedback_or_delay`

## Theme 8: Systemic Impacts of AI: Labor, Democracy, Geopolitics & Power (`waiting_or_movement`)
This theme looks at effects on whole societies: jobs, democracy, relations between countries, and electricity.
**Geopolitics** means how geography and resources shape power between countries.

- **Course Anchor:** Lecture 8: Systemic impacts of AI (`raw-material/frontier-sources/systemic-impacts-labor-democracy-resources-2026.md`)
- **Academia Signal:** Acemoglu (2024/2026); Brynjolfsson (2026); Eloundou (2026).
- **Academia Signal (continued):** Mytton (2021) & Li (2025) on data-center water and energy use. A data center is a building full of computers.
- **Academia Signal (continued):** Brands (2026) on geopolitics; Botvinick (2026) on political freedom.
- **Industrial Lab Signal:** Stanford HAI 2026 AI Index. HAI is Stanford's Institute for Human-Centered Artificial Intelligence.
- **Industrial Lab Signal (continued):** Anthropic and OpenAI indices of economic task exposure (Handa 2026; Massenkoff & McCrory 2026). These measure how much AI could take part in each work task.
- **Industry Production Signal:** People who run data centers wait years in queues for the electricity company to connect them. Local people push back on their water use.
- **Industry Production Signal (continued):** Export controls, government limits on selling goods abroad, hold up supply of advanced lithography machines that print chip circuits.
- **Industry Production Signal (continued):** Export controls also hold up supply of **accelerators**, the specialized chips that run AI models.
- **Gap Diagnosis:** Software spreads worldwide in weeks. Power grids, democratic oversight and worker retraining change over years.
- **Fundamental Limit:** `waiting_or_movement`
