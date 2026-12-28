# oxford-aics-ai-cognition-society-concepts-research — How does fast in-context lookup differ from slow weight updates in brains and transformers?

# Deep Survey 02: Ingredients of Intelligence: Key-Value Memory & Abstraction

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **fundamental_limit:** `sample_support`
- **pinned_sources:** `raw-material/uploaded/oxford-hip-lab/lecture2.txt`, `raw-material/frontier-sources/memory-abstraction-in-context-learning-2026.md`

The lines above record the state of this note and where it comes from.
`draft_awaiting_meaning_review` means this is a draft. No person has reviewed its meaning yet.
`claims_allowed: false` means nobody should quote this note as an established finding.
The pinned sources are the two files in this repository that the note draws on.
The fundamental limit `sample_support` means the core problem is how many examples a system has seen, and of what kinds.

## 1. Plain-English Question
How does fast lookup of recent examples differ from slow, lasting learning, in brains and in transformers?

A **transformer** is the type of neural network behind today's chatbots.
A neural network is a program that learns by adjusting many numbers until its outputs match examples.
Those stored numbers are called **weights**.
**In-context lookup** means using examples placed in the text the model is reading right now.
A **weight update** means changing the stored numbers themselves, which is slow and lasting.

## 2. What Happens
A transformer reads text as **tokens**, which are words or pieces of words.
Its **attention** step lets each new token look back at earlier tokens and pull in what is relevant.

Attention works as a fast **key-value memory**.
Each earlier token offers a "key", a label for what it is about.
Each earlier token also offers a "value", the content it carries.
A new token sends out a "query", a description of what it needs.
The model finds the keys that match the query best, then reads their values.

This note links this to **associative recall** in the **hippocampus**.
The hippocampus is a brain region needed for forming new memories of events.
Associative recall means one cue bringing back a linked memory.

Weight updates are the slow kind of memory.
They store statistical habits: patterns the model has seen many times during training.

## 3. Why It Works
The model matches a new query against stored key-value examples in the current text.
This lets it follow a new rule within seconds.
It does not need to change any of its billions of stored numbers, called **parameters**, to do so.

## 4. Why It Breaks (`sample_support`)
**Pre-training** is the first, long training stage on huge amounts of text.
The range of text seen there is called the training **distribution**.

Sometimes a task falls far outside that distribution.
Then the examples in the current text stop helping the model handle new cases.
**Sample efficiency** means learning a lot from few examples.
People show high sample efficiency.
On such far-off tasks, the model loses the sample efficiency a person would show.

## 5. Exact Disproof Test
This test could show the explanation is wrong.

1. Pick new **compositional tasks**: tasks where the answer comes from combining known parts in a new way.
2. Give the model only 3 (Assumed) examples of each task.
3. In one condition, put the examples in the text and let the model use in-context lookup.
4. In the other condition, use **gradient fine-tuning**, a slow method that changes the weights, on the same examples.
5. Compare **few-shot accuracy**, the share of right answers after seeing only a few examples, between the two conditions.

## 6. Three-Lens Evidence Synthesis
This section sorts the evidence into three groups.
The groups are university research, research labs at companies, and systems that companies run for real users.

### Academia
- Summerfield & Stachenfeld (2026).
- Teyler & DiScenna (1986) on hippocampal indexing. This is the idea that the hippocampus stores a pointer to where the parts of a memory are kept elsewhere in the brain.
- Gershman (2024).
- Whittington (2020).
- Chan (2022) on data-distributional drivers of in-context learning. This asks which features of the training data make in-context learning appear.

### Industrial labs
- Brown (2020) on few-shot prompting. **Few-shot prompting** means putting a handful of worked examples in the text given to the model.
- Templeton (2024) on sparse feature abstractions. These are internal patterns in a model where only a few units are active for each idea.
- Huh (2024) on convergent representations across vision and language models. This means models trained on images and models trained on text end up storing ideas in matching ways.

### Industry production
- Teams that run AI products use examples in the **context window** to switch a model to a new task fast.
- The context window is the text the model can read at once.
- Some workflows become stable and are used at high volume.
- Teams then **distill** those workflows into fine-tuned weights. This means training the model's stored numbers to do the task without the examples.
- This cuts token cost, the price paid for each token the model reads and writes. The examples no longer need to be sent every time.

## 7. Open Gap
Transformers still need far more pre-training tokens than a human child before fast in-context learning appears.
The gap is orders of magnitude. One order of magnitude is a factor of ten.

---

# How does fast in-context lookup differ from slow weight updates in brains and transformers?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** lookup, weights, examples, memory

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How does fast in-context lookup differ from slow weight updates in brains and transformers?

An AI model can read a few examples in your message and follow their pattern. It does this in seconds. It does not change what it learned in its long training. This fast skill fails when a task is far from anything it saw before.

## 5-Rung Why-Ladder (Fundamental Limit: `sample_support`)
1. **What changed:** A transformer is the type of AI model behind modern chatbots. Inside it, a step called attention acts as a fast memory over the recent words (tokens). Each word gets a key, used to find it, and a value, the content it passes on. The course links this key-value memory to associative recall in the hippocampus. The hippocampus is a brain area that links related memories. Slow changes to the model's weights, the numbers set in training, store long-term statistical habits.
2. **Why it helps:** The model matches a new question against the stored keys and values. This lets it pick up a new rule in seconds. It does not have to change any of its billions of parameters, the stored numbers set in training.
3. **Why that matters:** Keeping fast lookup apart from slow weight changes explains one thing. It shows how brains and transformers can switch tasks quickly.
4. **Simple picture:** A user's message sits in the model's current text window. Attention compares the newest question with the keys of earlier words in that window. It then copies the matching values forward into the answer.
5. **What would disprove it:** Pick new tasks that combine known parts in new ways (compositional tasks). Give only 3 (Assumed) examples per task. Compare the share of right answers from in-context lookup with slow gradient fine-tuning. Gradient fine-tuning makes small step-by-step changes to the weights. If lookup does not do as well from so few examples, the explanation is wrong.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A user pastes three (Assumed) examples into a chatbot. Each shows a date in one style and the same date in a new, made-up style. The user then types another date. The chatbot writes it in the new style. Nobody retrained the chatbot.
- **Where the analogy breaks:** The example does not show what happens inside the model. It does not show that the new rule lives only in the current message. It also leaves out how much text the model needed first. Human children grasp new rules from far fewer total lifetime words than a transformer needs during pre-training, its first large training run.
- **Boundary / counterexample:** Some tasks fall far outside what the model saw in pre-training. Then the examples in the prompt stop helping. The model no longer learns from as few examples as a human does.
- **Transfer puzzle:** A support worker pastes a few past tickets into a chatbot. Each ticket shows the team that handled it. The chatbot then sorts new tickets to the right teams. Then a ticket arrives about a product launched after the model was trained. The chatbot sends it to the wrong team. *How would you test whether too few relevant examples (sample_support) is causing the failure here?*
  - *Strong answer:* Says prompt examples help only when the task looks like what the model saw in pre-training. Links the failure to sample_support. Names a test: add examples about the new product to the prompt, and see if the sorting becomes right.
  - *Common misconception:* Treats right answers on familiar tickets as proof that the chatbot can handle any new ticket.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **In-Context Learning** (picking up a new rule from examples in the current prompt, without changing stored weights)
- **Source:** `research/deep-surveys/ingredients-of-intelligence-memory-abstraction.md` (SHA-256: `a863d6e72d1d9326…`)
- **What proof does not establish:** The source is a set of course lecture notes plus this repo's own lab simulations. They show how a mechanism works in controlled settings. They do not predict every future outcome in society. This is a draft; no person has reviewed it yet.
