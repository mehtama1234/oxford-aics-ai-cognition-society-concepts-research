# oxford-aics-ai-cognition-society-concepts-research — Why do compute concentration and grid limits shape who wins from AI across society?

# Deep Survey 08: Systemic Impacts of AI: Labor, Democracy, Geopolitics & Power

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **fundamental_limit:** `waiting_or_movement`
- **pinned_sources:** `raw-material/uploaded/oxford-hip-lab/lecture8.txt`, `raw-material/frontier-sources/systemic-impacts-labor-democracy-resources-2026.md`

The lines above record the state of this note and where it comes from.
`draft_awaiting_meaning_review` means this is a draft. No person has reviewed its meaning yet.
`claims_allowed: false` means nobody should quote this note as an established finding.
The pinned sources are the two files in this repository that the note draws on.
The fundamental limit `waiting_or_movement` means the core problem is the time it takes to build, move or change physical things and institutions.

## 1. Plain-English Question
Why do the concentration of computing power and the limits of the power grid shape who gains from AI across society?

AI stands for artificial intelligence.
**Compute** means the computing power used to train and run AI models.
**Compute concentration** means a few companies or countries own most of it.
The **power grid** is the network of power stations and lines that carries electricity.
**Geopolitics** means how geography and resources shape power between countries.

## 2. What Happens
Frontier AI, the most capable AI of its time, needs three physical things.

- **Chip supply chains** held by a few firms. These are the factories and firms that design and make the computer chips.
- **Data centers** that draw electricity on the scale of gigawatts. A data center is a building full of computers. A gigawatt is a billion watts, a unit of electric power.
- Water to cool those computers.

At the same time, frontier AI changes two parts of society.

- It reshapes markets for **cognitive labor**: paid work done mainly by thinking, such as writing, analysis and coding.
- It increases how much states are able to watch their people, called **state surveillance capacity**.

## 3. Why It Works
Firms put computing power and money in a few places.
This drives fast gains in what their AI can do.
It brings high output per worker for the firms that own frontier computing infrastructure.

## 4. Why It Breaks (`waiting_or_movement`)
Physical and social change is slow.
Building out the power grid takes years.
Water supplies have limits.
Institutions retrain workers slowly.

Software rollout is fast.
The slow parts fall behind the fast part.
This puts more market power in fewer hands.
It also widens economic tension and tension between countries.

## 5. Exact Disproof Test
This test could show the explanation is wrong.

1. In each region, measure how fast data-center electricity demand grows, in **megawatts**. A megawatt is one thousandth of a gigawatt.
2. In each region, measure how fast data-center demand for cooling water grows.
3. Measure how long it takes to build a **grid interconnection**: the connection that lets a new site draw power from the grid.
4. Measure how fast workers actually move into new jobs.
5. Compare the growth in demand against the build time and the worker transition rates.

## 6. Three-Lens Evidence Synthesis
This section sorts the evidence into three groups.
The groups are university research, research labs at companies, and systems that companies run for real users.

### Academia
- Acemoglu (2024/2026).
- Brynjolfsson (2026).
- Eloundou (2026).
- Mytton (2021) & Li (2025) on data-center water and energy use.
- Brands (2026) on geopolitics.
- Botvinick (2026) on political freedom.

### Industrial labs
- Stanford HAI 2026 AI Index. HAI is Stanford's Institute for Human-Centered Artificial Intelligence. The AI Index is its yearly report on AI.
- Anthropic and OpenAI indices of economic task exposure. These measure how far each work task is exposed to AI, meaning how much AI could take part in it.
- Sources: Handa 2026; Massenkoff & McCrory 2026.

### Industry production
- People who run data centers face these problems.
- **Utility wait queues** that last years: lines of projects waiting for the electricity company to connect them.
- Local anger about how much water data centers use.
- **Export controls** that hold up supply. These are government rules that limit selling some goods abroad.
- The controls cover advanced **lithography**, the machines that print circuit patterns onto chips.
- They also cover **accelerators**, the specialized chips that run AI models.

## 7. Open Gap
Software spreads worldwide in weeks.
Power grids, democratic oversight and worker retraining change over years.

---

# Why do compute concentration and grid limits shape who wins from AI across society?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** power, water, jobs, rules

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why do compute concentration and grid limits shape who wins from AI across society?

The most advanced AI needs chips, electricity and cooling water. These end up held by a few giant firms. Power grids and worker retraining move far slower than software.

## 5-Rung Why-Ladder (Fundamental Limit: `waiting_or_movement`)
1. **What changed:** Frontier AI means the most advanced AI systems. It needs chip supply chains held by a few firms. It needs data centers, buildings full of computers, that draw gigawatts of power. It also needs cooling water. At the same time, it is changing jobs built on thinking work. It also adds to what states can do to watch people (surveillance).
2. **Why it helps:** Putting compute, meaning computing power, and money in one place lets a firm improve its models fast. Firms that own the frontier chips, buildings and power lines (infrastructure) get high productivity.
3. **Why that matters:** Bottlenecks in infrastructure and the concentration of the market decide who captures the gains. They also decide who bears the costs.
4. **Simple picture:** A company can release software around the world in weeks. High-voltage power lines take years to build. Water permits and worker retraining also take years.
5. **What would disprove it:** In each region, measure how fast data-center power demand in megawatts grows. Measure how fast cooling-water demand grows. Compare both with the time it takes to connect new supply to the local grid. Also compare them with measured rates of workers moving to new jobs. If supply and retraining keep pace with demand, the explanation is wrong.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A regional power company has a five-year (Assumed) wait list for new substations. A substation is a site that lowers power from big lines for local use. Meanwhile, local requests for power from AI data centers triple (Assumed). This is a sample case, not a reported measurement.
- **Where the analogy breaks:** The example shows power only. It does not show water use, job changes or democratic oversight. Faster software releases do not remove physical limits on power generation, cooling water or democratic oversight.
- **Boundary / counterexample:** Grid building, water limits and slow retraining in institutions all lag behind fast software rollout. This concentrates market power. It also widens economic and geopolitical tension.
- **Transfer puzzle:** A town approves a large new warehouse run by robots. The robots arrive within months. The local college needs years to start a course that retrains the workers who lost their jobs. *How would you test whether slow movement of workers into new jobs (waiting_or_movement) is causing the harm here?*
  - *Strong answer:* Says the robots arrive faster than retraining can happen. Links the harm to waiting_or_movement. Names a test: compare the dates jobs were cut with the dates retrained workers found new jobs.
  - *Common misconception:* Treats a fast rollout or quick profit as proof that the change helps the whole town.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Systemic AI Risk** (wide harm to the economy, politics or physical systems such as power grids, which builds up slowly across society rather than in one single accident)
- **Source:** `research/deep-surveys/systemic-impacts-labor-democracy-resources.md` (SHA-256: `032ad19cec82e369…`)
- **What proof does not establish:** The source is a set of course lecture notes plus this repo's own lab simulations. They show how a mechanism works in controlled settings. They do not predict every future outcome in society. This is a draft; no person has reviewed it yet.
