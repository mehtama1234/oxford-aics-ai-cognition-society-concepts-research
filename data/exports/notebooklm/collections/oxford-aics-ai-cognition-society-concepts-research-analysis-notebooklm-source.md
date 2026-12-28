# oxford-aics-ai-cognition-society-concepts-research — Collection: analysis

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-28`) | Files: 3

## Source: `analysis/survey/sota-themes-subthemes-trends-atlas.md`

# Oxford AICS: 32-Subtheme Plain-English Trends and Subtrends Atlas

> **Draft Status:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false`
> **Writing Standard:** Everyday words only. No clichés. No comparisons to other fields. Every mechanism is linked to one of the six physical limits and a concrete disproof test.

This is a draft. No person has reviewed its meaning yet. The `claims_allowed: false` line means nobody may quote it as a proven claim.

## What this file is

AICS stands for AI, Cognition and Society. It is a course taught at the University of Oxford. AI stands for artificial intelligence: computer programs that learn patterns from data.

This file sorts the course into 8 themes (Measured: counted in this file). Each theme holds 4 subthemes, so there are 32 subthemes in all. Each subtheme is a current direction in research.

Each subtheme has the same parts:

- **Horizon:** when the trend matters. "Active Now" means 2025-2026. "Emerging" means 2027-2029. "Structural" means 2029-2031. These dates are the file's own planning guesses, not measured facts.
- **Subtrend:** the trend in one sentence.
- **What happens:** what the systems or people do, step by step.
- **Why it works:** the reason the approach helps.
- **Why it breaks:** the limit that stops it, named by one of the six limits below.
- **How to prove it wrong:** a test whose result could show the explanation is false.
- **Verified source:** the lecture or paper the entry draws on.

The file names its sources. It does not quote page numbers or file hashes for them.

Most numbers in the "How to prove it wrong" lines are test settings this file proposes. They are marked (Assumed). No one in this repository has run those tests.

## The six limits

Every "Why it breaks" line points to one of six limits. The tag in code font is the name used across this repository.

- `information`: the system lacks the facts or signals it would need.
- `waiting_or_movement`: things take time to build, move, or approve.
- `feedback_or_delay`: errors show up late, or a correction arrives too late.
- `sample_support`: the training examples do not cover the case at hand.
- `boundary_constraint`: a hard edge, such as a rule, a cost, or the physical world, blocks the system.
- `incentive_or_proxy_gap`: people or systems are rewarded for a stand-in score, not for the real goal.

## Theme 1: Laws of thought and neuro-symbolic foundations

*Main trend:* New systems join two kinds of program. One kind is a neural network. A **neural network** is a program that learns to predict patterns from many examples. The other kind is a symbolic checker. A **symbolic checker** is a program that applies exact logic rules and gives a yes-or-no verdict. In these hybrid systems, the neural network makes guesses and the checker confirms them.

### Neuro-symbolic formal proof checking (`information`)

- **Horizon:** Active Now (2025-2026).
- **Subtrend:** Language models write draft proofs. Formal checkers, such as Lean 4, check every step. A **language model** is a neural network trained to predict the next word in text. **Lean 4** is a program that checks mathematical proofs written in its own exact code.
- **What happens:** First, the neural model proposes math steps. It writes them in plain text or in formal code. Next, a fixed logic checker reads each step. The checker accepts only proofs where every step follows the rules. It rejects any proof with a broken step.
- **Why it works:** The number of possible proofs is huge. The neural model narrows the search to steps that look promising. The checker then catches every logical slip the model makes.
- **Why it breaks (`information`):** Some real-world problems cannot be written in formal logic. When that happens, the checker has nothing to check. It cannot confirm the answer.
- **How to prove it wrong:** Take competition theorems the model has never seen. Measure how many proofs pass, first with the checker in the loop and then without it.
- **Verified source:** Oxford Lecture 1 (Fodor & Pylyshyn 1988; Griffiths 2026) + Lean 4 neuro-symbolic verifiers.

### Gaps in combining known pieces in new ways (`sample_support`)

- **Horizon:** Active Now (2025-2026).
- **Subtrend:** Models handle common word combinations well. They still fail on rare combinations nested inside each other. Researchers call this skill **compositional generalization**: using known pieces in new arrangements.
- **What happens:** A model learns from f

## Source: `analysis/survey/themes-and-3-lens-survey.md`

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
- **Industrial Lab Signal (continued):** Templeton (2024) on sparse feature abstractions, internal patte

## Source: `analysis/syllabus/unified-course-lecture-structure.md`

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
- **Oxford Sample Essay Question:** Describe how AI research and cognitive science were shaped by the debate between symbolist and connectionist 
