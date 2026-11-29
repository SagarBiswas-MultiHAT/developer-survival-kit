# Spaced Repetition and the Ebbinghaus Forgetting Curve

Learning something once is rarely enough to keep it. Without regular reinforcement, your brain naturally sheds unused information, often losing most of a new topic within the first few days. **Spaced repetition** counters this drop by scheduling short, deliberate review sessions at expanding intervals, catching each memory right before it fades and transferring it into long-term storage.

![Ebbinghaus Forgetting Curve with Spaced Repetition (30-Day Full Cycle)](../assets/spaced-repetition.png)

*Full-cycle 30-day forgetting curve generated via [`assets/spaced-repetition.py`](./assets/spaced-repetition.py), showing active retention curves across five review sessions (Days 1, 3, 7, 14, and 30) alongside unreviewed decay trajectories.*

---

## How to Read Every Element of the Graph

Every line, color, and marker in `assets/spaced-repetition.png` represents a specific part of how memory decays and strengthens over time.

### 1. Axes and Scale
* **Vertical Axis (`Memory retention (%)`):** Runs from `0%` (complete forgetting) to `100%` (full immediate recall) in `10%` increments. Showing the full `0%` to `100%` range illustrates both how steep unreviewed forgetting is and how effectively spaced reviews keep recall in the upper band.
* **Horizontal Axis (`Elapsed time (days)`):** Covers a complete `30`-day cycle with major gridlines every `5` days (`0` to `30`). The grid stops cleanly at Day `30`, while the last two curves extend slightly past Day `30` (to Day `32.5`) into open white space to illustrate how retention behaves after the 30-day milestone.

### 2. Top Orange Annotations
* **`First learned` (Day 0):** Marks the initial study session where comprehension starts at `100%`.
* **`Reviewed (Days 1, 3, 7, 14, 30)`:** A horizontal bracket with five downward arrows pinpointing each scheduled review session. Notice how the gaps between arrows grow wider over time (`1`, `2`, `4`, `7`, and `16` days).

### 3. Horizontal Grey Dashed Line (`70%` Review Threshold)
The faint dashed line running left to right across `70%` marks the **review trigger threshold**. Instead of waiting until you forget everything and have to relearn from scratch, each review is timed right as retention approaches `70%`. At this point, recalling the material still requires real mental effort (which strengthens the memory trace), yet most of the core structure is still intact.

### 4. Solid Teal Curves (`100%` down to `70%`)
The teal curves trace your **active retention path** when you stick to the review schedule. Two things stand out as you move from left to right:
* Every active curve starts at `100%` and decays smoothly to `70%` right on the next scheduled review day.
* **Each successive curve is flatter than the last.** After Day `0`, memory drops to `70%` in just `1` day. After the Day `14` review, it takes `16` full days to drop by that same `30%`. After the Day `30` review, the teal line barely dips past Day `30` (still sitting at about `97.1%` on Day `32.5`).

### 5. Vertical Teal Dashed Lines (`70%` up to `100%`)
The vertical dashed teal lines at Days `1`, `3`, `7`, `14`, and `30` read from **bottom to top (`70%` to `100%`)**.
* Memory fades gradually across days, which is why decay is drawn as a smooth solid curve.
* A focused review restores recall within a single session, causing retention to jump straight back to `100%` on the same day. The vertical dashed style separates that sudden recall reset from time-based forgetting.

### 6. Faded Grey Curves (Decay Without Review)
Each grey curve continues seamlessly from a `70%` junction along the exact same mathematical slope as its teal segment. These curves answer a simple question: *"What happens if I skip this review?"*
* **Skip Day 1:** Retention plunges to about `34.3%` by Day `3`, `8.2%` by Day `7`, and drops near `0%` by Day `16` to `17`.
* **Skip Day 3:** Retention slides to roughly `9.9%` by Day `14` and `0.6%` by Day `30`.
* **Skip Day 7:** Retention still holds at about `9.0%` by Day `30`.
* **Skip Day 14:** Retention remains around `31.0%` by Day `30`.
* **Skip Day 30:** Even without the Day `30` review, the memory decays slowly enough to remain at roughly `66.2%` on Day `32.5`.

Even when you miss a later review, prior repetitions dramatically cushion the fall.

---

## Complete 30-Day Review Breakdown

| Stage | Day | Gap Since Last Session | Memory Stability ($S$) | Active Path (Teal) | If Next Review Is Skipped (Grey Curve) |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **First learned** | Day 0 | - | $2.80$ days | `100%` to `70%` (Days 0 to 1) | Drops to `34.3%` (Day 3), `8.2%` (Day 7), and nears `0%` around Day 17 |
| **Review 1** | Day 1 | 1 day | $5.61$ days | `100%` to `70%` (Days 1 to 3) | Drops to `34.3%` (Day 7), `9.9%` (Day 14), and `0.6%` (Day 30) |
| **Review 2** | Day 3 | 2 days | $11.21$ days | `100%` to `70%` (Days 3 to 7) | Drops to `37.5%` (Day 14) and `9.0%` (Day 30) |
| **Review 3** | Day 7 | 4 days | $19.63$ days | `100%` to `70%` (Days 7 to 14) | Drops to `31.0%` (Day 30) |
| **Review 4** | Day 14 | 7 days | $44.86$ days | `100%` to `70%` (Days 14 to 30) | Continues past Day 30 to `66.2%` on Day 32.5 |
| **Review 5** | Day 30 | 16 days | $84.11$ days | `100%` to `97.1%` (Day 32.5) | Reaches `70%` on Day 60 (next 30-day review) |

---

## What to Do After Day 30

In the model shown in the chart, the Day `30` review sets the next target interval to `30` days, making **Day 60** your next scheduled review. From there, intervals typically expand by roughly $2\times$ after each clean recall:

1. **Day 60** (1 month after Day 30)
2. **Day 120** (2 months later)
3. **Day 240** (4 months later)
4. **Day 365+** (annual light refresh)

Once you pass the 30-day mark, adjust your next gap based on how the recall actually felt rather than sticking rigidly to a calendar:
* **Recalled effortlessly:** Double the interval (`60` -> `120` -> `240` days).
* **Recalled with noticeable hesitation:** Multiply the gap by roughly $1.5\times$ (for example, Day `45`, then Day `70`).
* **Drew a blank:** Reset the topic back to the short cycle (`Day 1`, `Day 3`, `Day 7`) to rebuild the foundation.

---

## Executing Reviews: Active Recall Over Rereading

The vertical jump back to `100%` only happens if you **actively retrieve** the material. Passively rereading highlighted notes or rewatching lectures creates an illusion of familiarity without strengthening memory pathways. Think of studying like learning a sport or an instrument: short, consistent practice sessions where you actually perform the skill beat cramming once every couple of weeks.

Practical ways to run each spaced review session:
* **Closed-book brain dump:** Close your notes and write down or sketch everything you remember on a blank sheet, then check only what you missed.
* **Spaced flashcards:** Test yourself on atomic questions (concept definitions, code patterns, architectures, or formulas) and grade your recall honestly before flipping the card.
* **Teach it out loud:** Explain the concept in plain language without looking at your reference. Any spot where you stumble reveals the exact gap to reinforce.
* **Apply it in practice:** Solve a fresh problem, write a small snippet from memory, or trace a scenario without documentation.

---

## Mathematical Model Behind the Chart

The curves in `assets/spaced-repetition.png` follow the classic exponential Ebbinghaus decay equation:

$$R(t) = 100 \cdot e^{-(t - t_0)/S}$$

Where:
* $R(t)$ is memory retention (in percent) at elapsed time $t$ (in days).
* $t_0$ is the day of the initial learning or most recent review session.
* $S$ is the **memory stability** constant (in days), which increases after every successful review and controls how slowly the curve flattens.

To ensure every active teal segment reaches the exact `70%` review threshold after its scheduled interval $\Delta t$, the decay rate constant $k$ and each segment's stability $S$ are computed as:

$$k = -\ln(0.70) \approx 0.3567, \qquad S = \frac{\Delta t}{k}$$

### Modeling Assumptions to Keep in Mind
This graph is a clean, deterministic model designed for visual clarity:
* **Uniform `70%` trigger:** Real retention targets vary by subject (critical fundamentals or exams often warrant an `80%` to `90%` threshold, while broad reference material can sit lower).
* **Full `100%` reset:** Actual post-review recall depends on retrieval quality, sleep, and conceptual depth rather than snapping to a perfect `100%` every time.
* **Reproducibility:** You can tweak the review days, target threshold (`R_TARGET`), or color palette directly inside [`assets/spaced-repetition.py`](./assets/spaced-repetition.py) and re-run it to regenerate the figure.

---

## References and Inspiration
* **Hermann Ebbinghaus (1885):** *Memory: A Contribution to Experimental Psychology* (original experimental foundation of the forgetting curve and spacing effect).
* **University of Pittsburgh, Dietrich School of Arts & Sciences Study Lab:** Conceptual structure for illustrating spaced repetition intervals and active recall over passive rereading.