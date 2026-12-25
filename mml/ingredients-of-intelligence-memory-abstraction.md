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
