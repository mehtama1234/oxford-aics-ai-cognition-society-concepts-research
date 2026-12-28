# oxford-aics-ai-cognition-society-concepts-research — Why did distributed neural networks beat hand-written logic rules on everyday language?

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

---

# Why did distributed neural networks beat hand-written logic rules on everyday language?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** rules, weights, patterns, errors

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why did distributed neural networks beat hand-written logic rules on everyday language?

Rules written by hand break on messy everyday speech. Some programs instead learn word patterns from huge amounts of example text. These programs cope with typos, slang and new ways of saying things.

## 5-Rung Why-Ladder (Fundamental Limit: `information`)
1. **What changed:** Early thinkers, from Leibniz and Boole to symbolic AI engineers, wrote out explicit logic rules. Symbolic AI means programs built from such hand-written rules. Connectionists took another path. They trained layered networks of numbers to predict words from data.
2. **Why it helps:** In a network, each word is stored as many numbers spread across it (a distributed representation). These numbers capture fuzzy word meaning, context and rare phrasing. Fixed grammar trees cannot list all of these cases.
3. **Why that matters:** Modern language models handle real ambiguity in language. Decades of hand-coded grammar rules could not cover it.
4. **Simple picture:** A fixed grammar tree is a set of hand-written rules for how sentences are built. It rejects any sentence with a typo or slang. A trained network instead scores how close a sentence is to many learned word features.
5. **What would disprove it:** Test two programs. One is a symbolic parser, which breaks sentences into parts by fixed rules. The other is a neural classifier, a trained network that sorts text into labels. Use clean, nested logic sentences and noisy real-world rewordings. Compare the exact share each gets right on each set. If the network does not do better on noisy text, the explanation is wrong.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A support desk uses fixed keyword rules to send messages to the right team. A customer writes 'screen went dark' instead of 'display failed'. The rules miss the message. A trained text network sends both phrases to the same repair queue.
- **Where the analogy breaks:** The example shows one kind of wording change only. It does not show tasks that need strict logic. Matching nearby phrasing does not guarantee the network obeys strict mathematical or legal logic.
- **Boundary / counterexample:** Pure pattern prediction has no built-in logical guarantees. So a network can break simple rules for combining parts. This happens when phrasing moves outside its training text.
- **Transfer puzzle:** A bank uses a trained text model to read fee terms in contracts. One contract says a fee applies 'unless not waived'. The model reads the double negative the wrong way round. *How would you test whether missing logical structure in what the model learned (information) is causing the failure here?*
  - *Strong answer:* Says the model learned word patterns, not strict logic rules. Links the failure to information: its training text did not give it the logic of double negatives. Names a test: compare it with a symbolic parser on contract sentences with double negatives.
  - *Common misconception:* Treats right readings of ordinary sentences as proof that the model follows strict logic.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Connectionist Neural Network** (a layered grid of adjustable numbers, trained by cutting its prediction errors on examples)
- **Source:** `research/deep-surveys/laws-of-thought-symbolic-connectionist.md` (SHA-256: `8fde641d43bd91a3…`)
- **What proof does not establish:** The source is a set of course lecture notes plus this repo's own lab simulations. They show how a mechanism works in controlled settings. They do not predict every future outcome in society. This is a draft; no person has reviewed it yet.
