# oxford-aics-ai-cognition-society-concepts-research — When does an AI tutor help people learn versus quietly weaken their own skills?

# Deep Survey 05: AI and Human Knowledge: Skill Loss from AI Help & the Digital Commons

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **fundamental_limit:** `information`
- **pinned_sources:** `raw-material/uploaded/oxford-hip-lab/lecture5.txt`, `raw-material/frontier-sources/ai-human-knowledge-learning-commons-2026.md`

The lines above record the state of this note and where it comes from.
`draft_awaiting_meaning_review` means this is a draft. No person has reviewed its meaning yet.
`claims_allowed: false` means nobody should quote this note as an established finding.
The pinned sources are the two files in this repository that the note draws on.
The fundamental limit `information` means the core problem is about what facts a person or system has, and what it lacks.

## 1. Plain-English Question
When does an AI tutor help people learn, and when does it quietly weaken their own skills?

AI stands for artificial intelligence.
An **AI tutor** is a chatbot set up to help a student study.
The **digital commons** is the shared body of knowledge that people write and post openly online.

## 2. What Happens
**Generative AI** is AI that produces new text, pictures or other media on request.
It fills websites, forums and other online places with large amounts of machine-made text and media.
This machine-made material is called **synthetic** content.
At the same time, it gives students and writers instant answers.

## 3. Why It Works
Some AI tutors are **scaffolded**: they give step-by-step support instead of the answer.
They ask guiding questions.
They hold back the final answer.
In controlled classroom trials, such tutors raised how well students learned to solve problems on their own.

## 4. Why It Breaks (`information`)
A tool that writes the answer directly lets students skip the thinking.
Students do better while the tool is open.
Then the tool is taken away.
Now they score worse than peers who never had the tool.

## 5. Exact Disproof Test
This test could show the explanation is wrong.

It is a **randomized controlled trial (RCT)**: students are assigned to groups by chance, so the groups start out alike.

1. Group one studies with an AI that gives direct answers.
2. Group two studies with an AI that gives **Socratic hints**: guiding questions that lead the student to work it out.
3. Group three studies with no AI.
4. All groups then sit a **closed-book transfer exam**. They have no notes and no AI, and the questions apply the ideas to new problems.
5. Compare the exam scores of the three groups.

## 6. Three-Lens Evidence Synthesis
This section sorts the evidence into three groups.
The groups are university research, research labs at companies, and systems that companies run for real users.

### Academia
- Bastani et al. (2025), a causal trial in high-school maths. A causal trial is designed to show what causes what, not only what goes together.
- Kestin et al. (2025), an RCT of an AI tutor for physics.
- Rottger (2024).
- Autor (2026).
- Sourati & Luettgau (2026).

### Industrial labs
- **Disclosure watermarks**: hidden marks in AI output that show it was made by AI.
- **Provenance metadata**: attached records of where a piece of content came from.
- **Pedagogical system prompts**: standing teaching instructions given to the model. They make it give hints at a steady pace instead of handing over full solutions.

### Industry production
- Search engines and online forums face more synthetic content than they can handle.
- This lowers the share of fresh, human-written material.
- People need that material when they look things up.
- Future AI models also need it as training data.

## 7. Open Gap
Finishing tasks fast with AI can hide a slow loss of skill over the long term.
This loss stays hidden unless someone measures what people remember and can do without AI help.

---

# When does an AI tutor help people learn versus quietly weaken their own skills?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** answers, hints, effort, memory

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** When does an AI tutor help people learn versus quietly weaken their own skills?

Getting full answers from AI makes homework faster today. But students then score lower on tests once the AI is gone. Getting hints instead keeps the learning. With hints, the student still does the thinking.

## 5-Rung Why-Ladder (Fundamental Limit: `information`)
1. **What changed:** Generative AI is software that writes text and makes images. It now fills online spaces with machine-made text and media. It also gives students and writers instant answers.
2. **Why it helps:** Some AI tutors ask guiding questions and hold back the final answer. These are called scaffolded tutors. In controlled classroom trials, students who used them got better at solving problems.
3. **Why that matters:** Finishing tasks faster in the short term can hide skill loss over time. Schools see this only if they test what students can recall without help.
4. **Simple picture:** A student copies a finished solution from a chatbot. The student skips the step of pulling the method from their own memory. That step is what builds lasting memory.
5. **What would disprove it:** Run a randomized controlled trial, a study where people are put into groups by chance. One group gets direct answers from AI. One group gets AI that only asks guiding questions (Socratic hints). One group gets no AI. Then give everyone a closed-book exam with new kinds of problems. If the direct-answer group does not score lower, the explanation is wrong.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Two math classes study with AI. One class gets final answers. The other class gets step-by-step hints. The answers class finishes faster in class. But it scores lower on the closed-book exam than the hints class.
- **Where the analogy breaks:** The example does not show why the score gap appears. It does not show how long the gap lasts. Getting more done while using an assistant does not mean the user learned the skill.
- **Boundary / counterexample:** Getting direct answers is a mental shortcut. Students do better while the tool is open. Once the tool is removed, they score worse than peers who never had it.
- **Transfer puzzle:** A new employee uses an AI assistant to write every database query at work. A query is a request that pulls data from a database. The assistant writes the full query each time. Months later, the assistant stops working during an outage. The employee cannot write a simple query alone. *How would you test whether the skill never got into the employee's own memory (information) and is causing the failure here?*
  - *Strong answer:* Says the employee never had to recall or build a query on their own. Links the failure to information: the skill was never stored in their memory. Names a test: compare unaided query tests for staff given full answers against staff given hints.
  - *Common misconception:* Treats fast work while the tool is on as proof that the person has learned the skill.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Cognitive Offloading** (handing mental work to an outside tool, so the brain does not build its own lasting memory of it)
- **Source:** `research/deep-surveys/ai-and-human-knowledge-learning-commons.md` (SHA-256: `5b290031db44fe53…`)
- **What proof does not establish:** The source is a set of course lecture notes plus this repo's own lab simulations. They show how a mechanism works in controlled settings. They do not predict every future outcome in society. This is a draft; no person has reviewed it yet.
