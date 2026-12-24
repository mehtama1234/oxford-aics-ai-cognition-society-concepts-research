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
