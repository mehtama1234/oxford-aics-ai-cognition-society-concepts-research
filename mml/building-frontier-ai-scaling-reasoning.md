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
