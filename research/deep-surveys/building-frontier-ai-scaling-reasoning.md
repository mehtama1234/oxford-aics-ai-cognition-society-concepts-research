# Deep Survey 03: Building Frontier AI: Scaling, RAG, Reasoning & Jagged Frontier

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **fundamental_limit:** `boundary_constraint`
- **pinned_sources:** `raw-material/uploaded/oxford-hip-lab/lecture3.txt`, `raw-material/frontier-sources/frontier-scaling-reasoning-jagged-frontier-2026.md`

The lines above record the state of this note and where it comes from.
`draft_awaiting_meaning_review` means this is a draft. No person has reviewed its meaning yet.
`claims_allowed: false` means nobody should quote this note as an established finding.
The pinned sources are the two files in this repository that the note draws on.
The fundamental limit `boundary_constraint` means the core problem is a hard edge on what a system can do.

## 1. Plain-English Question
Why can frontier AI solve Olympiad math problems yet still fail simple common-sense checks?

**Frontier AI** means the most capable AI systems that exist at a given time.
AI stands for artificial intelligence.
**Olympiad math** means problems from the hardest maths competitions for school students.

## 2. What Happens
Modern AI systems are built from four main parts.

1. **Compute scaling laws.** These are measured rules showing that a model's errors fall in a steady way as training uses more computing power and data.
2. **Retrieval-Augmented Generation (RAG).** Before answering, the system searches a set of documents and puts the matching passages in front of the model.
3. **Chain-of-Thought (CoT) reasoning.** The model writes out its working step by step before it gives a final answer.
4. **External tool scaffolds.** This is code that lets the model call other programs. Examples are a calculator, a search engine or a code runner.

## 3. Why It Works
These parts spend computing power on general methods.
One general method is search: trying many possible answers.
Another is looking up outside documents.
A third is checking each step of the working.

**Heuristics** are shortcut rules that people code by hand for one kind of problem.
On **verifiable domains**, the general methods beat hand-coded heuristics.
A verifiable domain is a field where a program can check if an answer is right, such as maths or code that must pass tests.

## 4. Why It Breaks (`boundary_constraint`)
Skill across tasks is uneven.
This pattern has a name: the **Jagged Frontier**.
Models do well on tasks inside the verifiable areas they were trained on.
They fail suddenly when a task needs one of three things they lack.

- **Memory consolidation**: turning new experiences into lasting knowledge over time.
- **Self-calibration**: knowing how likely its own answer is to be right.
- **Physical embodiment**: having a body that senses and acts in the real world.

## 5. Exact Disproof Test
This test could show the explanation is wrong.

1. Build pairs of tasks. One task in each pair is verifiable maths.
2. The other task in each pair is a common-sense task. It is **out of distribution**: unlike the data the model was trained on.
3. Give the model the same, fixed amount of computing power for every task.
4. Measure accuracy, the share of right answers, on each kind of task.
5. Measure **calibration error**: the gap between how sure the model says it is and how often it is right.

## 6. Three-Lens Evidence Synthesis
This section sorts the evidence into three groups.
The groups are university research, research labs at companies, and systems that companies run for real users.

### Academia
- Sutton (2019), the Bitter Lesson. This essay argues that general methods using more computing power win over hand-built human knowledge.
- Kaplan (2020) on scaling laws.
- Lewis (2020) on RAG.
- Wei (2022) on Chain-of-Thought.
- ARC Prize Foundation (2026) on fluid intelligence tests. **Fluid intelligence** is the ability to solve new problems that do not depend on stored knowledge.

### Industrial labs
- Guo (2025) on reasoning models trained with reinforcement learning. **Reinforcement learning** trains a model by rewarding outputs that turn out right.
- Kwa (2025) on agentic task-horizon scaling. An **agent** is an AI system that takes actions in steps. The task horizon is how long a task it can finish.
- Botos (2026) and Mineault (2026) on missing memory consolidation and embodiment.

### Industry production
- Companies that deploy models add two things around them.
- One is a **retrieval index**: a searchable store of the company's own documents.
- The other is a set of **tool verifiers**: programs that check the model's outputs.
- They do this because a model working without sources **hallucinates** private facts. To hallucinate means to state made-up facts as true.
- A model working alone also fails on unusual cases without any warning.

## 7. Open Gap
Current model designs lack three things.
They lack continual memory consolidation, which means learning lasting lessons from new experience over time.
They lack reliable confidence calibration, which means knowing how far to trust their own answers.
They lack grounding in the physical world, which means links between words and real objects and events.
