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
