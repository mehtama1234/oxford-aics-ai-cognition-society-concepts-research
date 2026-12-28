# oxford-aics-ai-cognition-society-concepts-research — Why can frontier AI solve Olympiad math yet still fail simple common-sense checks?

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

---

# Why can frontier AI solve Olympiad math yet still fail simple common-sense checks?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** compute, search, steps, gaps

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why can frontier AI solve Olympiad math yet still fail simple common-sense checks?

AI makers add more computer power, document lookup and step-by-step working. This raises scores on tasks where answers can be checked. But the models still fail without warning outside those tested areas.

## 5-Rung Why-Ladder (Fundamental Limit: `boundary_constraint`)
1. **What changed:** Modern AI systems combine several parts. Compute means computing power. Scaling laws are measured rules for how results change as compute grows. Retrieval-Augmented Generation (RAG) means the model looks up documents before it answers. Chain-of-Thought (CoT) reasoning means the model writes out steps before its answer. Tool scaffolds are outside programs, such as calculators, that the model can call.
2. **Why it helps:** Spending compute on general search, document lookup and checking each step beats hand-coded rules of thumb. Such rules of thumb are called heuristics. This holds in areas where answers can be checked.
3. **Why that matters:** High test scores hide an uneven pattern called the Jagged Frontier. A model can be strong at math yet make simple common-sense mistakes.
4. **Simple picture:** A model reads the documents it looked up. It writes out in-between steps before it answers. On tasks with checkable answers, it gets more of them right. On unusual cases that nothing checks, it still makes mistakes.
5. **What would disprove it:** Fix the amount of compute. Test the model on pairs of tasks: checkable math tasks and common-sense tasks unlike its training data (out-of-distribution). Measure the share of right answers on each. Also measure calibration error, the gap between how sure the model says it is and how often it is right. If both task types score the same, the explanation is wrong.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** An engineering assistant writes a fast sorting routine, a program that puts items in order. The same assistant miscounts how many files are in a folder that holds three items (Assumed).
- **Where the analogy breaks:** The example does not show why the two tasks differ for the model. It does not show what was checked during training. Passing hard exams does not mean the system has general common sense. It also does not mean the system keeps memories across its working life.
- **Boundary / counterexample:** Skill forms a Jagged Frontier. Models do well inside areas that training could check. They fail without warning when a task needs lasting new memories (memory consolidation). They also fail when it needs an honest rating of their own confidence (self-calibration), or a physical body (embodiment).
- **Transfer puzzle:** A hospital tests a chatbot on a medical licensing exam, and it passes. A nurse then asks it to read a handwritten drug chart with an unusual layout. It misreads the dose. *How would you test whether the edge of what training could check (boundary_constraint) is causing the failure here?*
  - *Strong answer:* Says the exam sits inside what training could check, and the chart does not. Links the failure to boundary_constraint. Names a test: compare error rates on exam-style questions and on unusual real charts, with the same compute.
  - *Common misconception:* Treats a high exam score as proof that the chatbot is reliable on all nearby tasks.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Jagged Frontier** (an uneven edge of skill: the AI does well at hard formal tasks yet fails simple tasks close by)
- **Source:** `research/deep-surveys/building-frontier-ai-scaling-reasoning.md` (SHA-256: `0e3f148338234a31…`)
- **What proof does not establish:** The source is a set of course lecture notes plus this repo's own lab simulations. They show how a mechanism works in controlled settings. They do not predict every future outcome in society. This is a draft; no person has reviewed it yet.
