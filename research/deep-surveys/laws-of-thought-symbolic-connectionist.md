# Deep Survey 01: The Laws of Thought: Symbolic Rules vs. Neural Networks

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **fundamental_limit:** `information`
- **pinned_sources:** `raw-material/uploaded/oxford-hip-lab/lecture1.txt`, `raw-material/frontier-sources/oxford-aics-overview-and-laws-of-thought-2026.md`

The lines above record the state of this note and where it comes from.
`draft_awaiting_meaning_review` means this is a draft. No person has reviewed its meaning yet.
`claims_allowed: false` means nobody should quote this note as an established finding.
The pinned sources are the two files in this repository that the note draws on.
The fundamental limit `information` means the core problem is about what facts a system has, and what it lacks.

## 1. Plain-English Question
Why did neural networks beat hand-written logic rules at handling everyday language?

A **neural network** is a computer program built from many simple number-adjusting units.
It learns by changing those numbers until its outputs match examples.
A **distributed** network stores each idea across many units at once, not in one place.
A **hand-written logic rule** is an instruction a person types in by hand, telling the program exactly what to do with a sentence.

## 2. What Happens
Two groups of thinkers tried to describe thinking in different ways.

The first group wrote explicit logic rules.
It runs from the philosopher Leibniz and the mathematician Boole to the engineers of **symbolic AI**.
Symbolic AI is artificial intelligence (AI) built from symbols and rules that people write by hand.

The second group is the **connectionists**.
They trained neural networks with several layers of numbers.
Each network learned to predict words from large amounts of example text.

## 3. Why It Works
A neural network stores each word as a list of numbers spread across many units.
This is called a **distributed numeric representation**.

This lets the network hold three things that fixed rules struggle with.
First, it holds fuzzy word meaning, where a word's sense has no sharp edge.
Second, it holds context, the surrounding words that change what a word means.
Third, it holds rare phrasing.

A **grammar tree** is a fixed, hand-written chart of how sentence parts fit together.
People cannot list every possible phrasing in such a chart.
So fixed grammar trees miss real sentences that a trained network can still handle.

## 4. Why It Breaks (`information`)
A network that only predicts patterns has no built-in logical guarantees.
Nothing inside it forces it to follow a rule every time.

**Compositional rules** are rules for building a meaning from its parts.
An example: "not true" must mean the opposite of "true", whatever words come with it.
A network can break such simple rules.
This happens when the phrasing moves outside the kinds of text it was trained on.

## 5. Exact Disproof Test
This test could show the explanation is wrong.

1. Take a **symbolic parser**, a program that reads sentences using hand-written grammar rules.
2. Take a **neural classifier**, a trained network that sorts sentences into categories.
3. Give both programs clean sentences with logic nested inside logic.
4. Give both programs noisy real-world rewordings of sentences.
5. Compare how often each program gets the exact right answer on each set.

The explanation expects the parser to do well on clean nested logic.
It expects the network to do well on noisy rewordings.
If the results do not split this way, the explanation is in doubt.

## 6. Three-Lens Evidence Synthesis
This section sorts the evidence into three groups.
The groups are university research, research labs at companies, and systems that companies run for real users.

### Academia
- Fodor & Pylyshyn (1988) on systematicity. **Systematicity** is the ability to understand new combinations of parts you already know.
- Elman (1990) on recurrent structure. A **recurrent network** feeds its own earlier state back in, so it carries information from earlier words to later ones.
- Bengio (2003) on neural language models. A **language model** is a program that predicts the next word in a text.
- Griffiths (2026) and Suri & McClelland (2026).

### Industrial labs
- Distributed embeddings (Mikolov 2013). An **embedding** is the list of numbers a network uses to store one word.
- Neural machine translation (Wu 2016). This is translation done by a trained network, not by hand-written rules.
- These replaced hand-crafted translation rules in search and translation systems that companies run for the public.
- Those hand-crafted rules were brittle: they failed when a sentence fell outside what their authors had planned for.

### Industry production
- Live business systems join two parts together.
- One part is a **neural text encoder**, a trained network that turns text into lists of numbers.
- The other part is a set of **deterministic rule checks**: fixed tests that give the same answer every time.
- They need both because text predictors on their own still drop hard **schema constraints**.
- A schema constraint is a strict rule about the shape of data, such as "this field must hold a date."

## 7. Open Gap
Pure symbol rules cannot handle noisy everyday language on their own.
Pure word prediction cannot guarantee strict logical composition on its own.
Neither approach alone handles both at once.
