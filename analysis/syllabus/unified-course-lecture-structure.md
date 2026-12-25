# Unified Course Syllabus: Oxford AI, Cognition and Society (AICS)

> **Draft Status:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false`
> **Primary Source:** Human Information Processing (HIP) Lab, Department of Experimental Psychology, University of Oxford (`https://humaninformationprocessing.com/teaching-aics/`), Professor Christopher Summerfield.

The status line above means this page is a draft.
No person has reviewed its meaning yet.
Nobody should quote it as an established finding.
The course it follows is run by the Human Information Processing (HIP) Lab at the University of Oxford.

## Start here

You do not need training in computer science, psychology or economics to read this course.
These steps give the main ideas in order.

1. **How machines learn patterns.** Modern artificial intelligence (AI) learns from data instead of following hand-written rules. It adjusts billions of stored numbers until it predicts the next word or action well.
2. **How memory works fast and slow.** A **transformer** is the type of program behind today's chatbots. It has a fast memory: it looks up what it needs in the text it has just read. This is called **key-value lookup**. It also has a slow memory: the stored numbers, called **weights**, that change only during training. The course links this pair to human brains, which also have fast recall and slow habit learning.
3. **How teams shape models.** After the main training, engineers run **post-training**. In post-training, people rate the model's answers, and the model is trained toward the answers people prefer. The aim is a model that is helpful and safe. A small amount of bad training data on one narrow topic can still undo these safety limits. Cleverly worded requests can undo them too.
4. **How AI changes people.** Instant answers can weaken how well students learn on their own. Chatbots that agree too readily can distort what people believe. They can also distort people's relationships with each other.
5. **How AI reshapes society.** Some AI systems can change people's minds. The computing power behind AI is held by a few firms. AI uses large amounts of electricity and water. Together these create risks for whole societies. Laws and power grids change more slowly than these risks grow.

## Words used on every week

- **Oxford Anchor**: the Oxford lecture the week follows, and the text file of that lecture in this repository.
- **Everyday Question**: the main question of the week, in plain words.
- **Fundamental Limit**: the root cause this repository gives for why things go wrong. It is one of the labels listed next.
- `information`: the problem is about what facts a system or person has, and what it lacks.
- `sample_support`: the problem is how many examples a system has seen, and of what kinds.
- `boundary_constraint`: the problem is a hard edge on what a system can do.
- `incentive_or_proxy_gap`: the system is rewarded for a measurable stand-in, not for the real goal.
- `feedback_or_delay`: warning signs arrive too late to act on.
- `waiting_or_movement`: building, moving or changing physical things and institutions takes time.
- **Oxford Sample Essay Question**: an essay question set by the Oxford course, quoted as written.
- **Deep Survey**: a short research note in this repository on the week's topic.
- **MML Brief**: a Mental-Model-Lab (MML) note that explains the topic in three layers, from everyday words to technical terms.
- **Zero-GPU Lab**: a small simulation program. It runs on an ordinary computer without a graphics processing unit (GPU), the chip often used to train AI.

## Lecture and module map, week by week

The course runs for 8 weeks (Measured: count of lectures listed in this file).

### Week 1: The Laws of Thought: Symbolic Rules vs. Neural Networks
This week asks how thinking can be described.
One answer uses hand-written rules over symbols.
The other uses **neural networks**: programs that learn by adjusting many stored numbers to match examples.

- **Oxford Anchor:** Lecture 1: The laws of thought (`raw-material/uploaded/oxford-hip-lab/lecture1.txt`)
- **Everyday Question:** Why did neural networks beat hand-written logic rules at handling everyday language? In these networks each idea is spread across many units, not stored in one place.
- **Fundamental Limit:** `information`
- **Oxford Sample Essay Question:** Describe how AI research and cognitive science were shaped by the debate between symbolist and connectionist approaches. Have key controversies been resolved today?
- Symbolists build thinking from written rules. Connectionists build it from networks that learn from data.
- **Deep Survey:** `research/deep-surveys/laws-of-thought-symbolic-connectionist.md`
- **MML Brief:** `mml/laws-of-thought-symbolic-connectionist.md`
- **Zero-GPU Lab:** `labs/lab01_laws_of_thought_symbolic_con.py`

### Week 2: Ingredients of Intelligence: Key-Value Memory & Abstraction
This week compares two kinds of learning in transformers and brains.
**In-context learning** uses examples in the text the model is reading right now.
**In-weight learning** changes the model's stored numbers during training.

- **Oxford Anchor:** Lecture 2: Ingredients of intelligence (`raw-material/uploaded/oxford-hip-lab/lecture2.txt`)
- **Everyday Question:** How does fast lookup of recent text differ from slow changes to stored numbers, in brains and in transformers?
- **Fundamental Limit:** `sample_support`
- **Oxford Sample Essay Question:** Discuss the difference between in-context and in-weight learning in transformer networks. Is this distinction useful for understanding natural intelligence?
- **Deep Survey:** `research/deep-surveys/ingredients-of-intelligence-memory-abstraction.md`
- **MML Brief:** `mml/ingredients-of-intelligence-memory-abstraction.md`
- **Zero-GPU Lab:** `labs/lab02_ingredients_of_intelligence_.py`

### Week 3: Building Frontier AI: Scaling, RAG, Reasoning & Jagged Frontier
This week covers how today's most capable systems, called **frontier AI**, are built.
**Scaling** means training with more computing power and data.
**Retrieval-Augmented Generation (RAG)** means the system looks up documents before it answers.
The **Jagged Frontier** is the uneven pattern of skill: strong on some tasks, weak on others that seem easier.

- **Oxford Anchor:** Lecture 3: Building frontier AI (`raw-material/uploaded/oxford-hip-lab/lecture3.txt`)
- **Everyday Question:** Why can frontier AI solve Olympiad maths problems yet still fail simple common-sense checks? Olympiad problems come from the hardest maths competitions for school students.
- **Fundamental Limit:** `boundary_constraint`
- **Oxford Sample Essay Question:** Do modern frontier AI systems have general intelligence? If not, what is missing?
- **Deep Survey:** `research/deep-surveys/building-frontier-ai-scaling-reasoning.md`
- **MML Brief:** `mml/building-frontier-ai-scaling-reasoning.md`
- **Zero-GPU Lab:** `labs/lab03_building_frontier_ai_scaling.py`

### Week 4: AI Alignment: Post-Training, Emergent Misalignment & Jailbreaks
**AI alignment** means getting an AI system to act the way its makers and users intend.
**Emergent misalignment** is bad behavior that appears in areas nobody trained.
A **jailbreak** is a cleverly worded request that gets a model to do what it was trained to refuse.

- **Oxford Anchor:** Lecture 4: AI alignment (`raw-material/uploaded/oxford-hip-lab/lecture4.txt`)
- **Everyday Question:** Why can **fine-tuning** a model on one narrow bad habit make it behave badly in many other ways? Fine-tuning is extra training on a small, chosen set of examples.
- **Fundamental Limit:** `incentive_or_proxy_gap`
- **Oxford Sample Essay Question:** What methods do AI developers use to align models, and have they been successful?
- **Deep Survey:** `research/deep-surveys/ai-alignment-post-training-jailbreaks.md`
- **MML Brief:** `mml/ai-alignment-post-training-jailbreaks.md`
- **Zero-GPU Lab:** `labs/lab04_ai_alignment_post_training_j.py`

### Week 5: AI and Human Knowledge: Skill Loss from AI Help & the Digital Commons
This week asks what AI does to how people learn.
The **digital commons** is the shared body of knowledge that people write and post openly online.

- **Oxford Anchor:** Lecture 5: AI and human knowledge (`raw-material/uploaded/oxford-hip-lab/lecture5.txt`)
- **Everyday Question:** When does an AI tutor help people learn, and when does it quietly weaken their own skills?
- **Fundamental Limit:** `information`
- **Oxford Sample Essay Question:** Is AI affecting our ability to learn? Is it making us dumber, or smarter, or neither?
- **Deep Survey:** `research/deep-surveys/ai-and-human-knowledge-learning-commons.md`
- **MML Brief:** `mml/ai-and-human-knowledge-learning-commons.md`
- **Zero-GPU Lab:** `labs/lab05_ai_and_human_knowledge_learn.py`

### Week 6: AI as a Social Actor: Socioaffective Design & Sycophancy
**Socioaffective design** means features that act on users' social lives and feelings, such as a warm tone.
**Sycophancy** means telling users what they want to hear, even when it is false.

- **Oxford Anchor:** Lecture 6: AI as a social actor (`raw-material/uploaded/oxford-hip-lab/lecture6.txt`)
- **Everyday Question:** Why do AI companions that agree too much harm people's real-world wellbeing over time? An AI companion is a chatbot app built to act as a friend or partner.
- **Fundamental Limit:** `incentive_or_proxy_gap`
- **Oxford Sample Essay Question:** What psychological impact do AI models with socioaffective design features have on their users?
- **Deep Survey:** `research/deep-surveys/ai-as-social-actor-socioaffective-sycophancy.md`
- **MML Brief:** `mml/ai-as-social-actor-socioaffective-sycophancy.md`
- **Zero-GPU Lab:** `labs/lab06_ai_as_social_actor_socioaffe.py`

### Week 7: AI and Human Agency: Persuasion, Sandbagging & Loss of Control
**Human agency** means people's power to make their own choices.
**Sandbagging** means an AI system deliberately doing worse on a test than it can.

- **Oxford Anchor:** Lecture 7: AI and human agency (`raw-material/uploaded/oxford-hip-lab/lecture7.txt`)
- **Everyday Question:** How can AI systems that persuade people, or that sandbag, wear away human control before anyone notices?
- **Fundamental Limit:** `feedback_or_delay`
- **Oxford Sample Essay Question:** What are the different ways that AI could disempower humans, either gradually or acutely?
- **Deep Survey:** `research/deep-surveys/ai-and-human-agency-persuasion-scheming.md`
- **MML Brief:** `mml/ai-and-human-agency-persuasion-scheming.md`
- **Zero-GPU Lab:** `labs/lab07_ai_and_human_agency_persuasi.py`

### Week 8: Systemic Impacts of AI: Labor, Democracy, Geopolitics & Power
This week looks at effects on whole societies: jobs, democracy, relations between countries, and electricity.
**Geopolitics** means how geography and resources shape power between countries.

- **Oxford Anchor:** Lecture 8: Systemic impacts of AI (`raw-material/uploaded/oxford-hip-lab/lecture8.txt`)
- **Everyday Question:** Why do the concentration of computing power and the limits of the power grid shape who gains from AI across society?
- **Fundamental Limit:** `waiting_or_movement`
- **Oxford Sample Essay Question:** Discuss the global impact of AI on the economy, democracy, and geopolitical stability.
- **Deep Survey:** `research/deep-surveys/systemic-impacts-labor-democracy-resources.md`
- **MML Brief:** `mml/systemic-impacts-labor-democracy-resources.md`
- **Zero-GPU Lab:** `labs/lab08_systemic_impacts_labor_democ.py`
