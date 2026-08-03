# v5 — From Insight to Action
### How Advanced Analytics Chile turns the copper opportunity into an operating plan

*Strategy doc + chapter index. The chapter is BUILT — this file is now the rationale and the map; the on-slide copy lives in the exhibits.*

**Built as:** `deck/Chile-Copper-Concentrator-Analytics-v5.pptx` — 61 slides (the v4 market briefing + a new Section 07: a divider + 12 exhibits). Exhibit builders in `src/chile_kpis_v5.py`; assembled by `deck/build_deck_v5.py` (rebuild: `python3 deck/build_deck_v5.py`).

---

## PART 1 — The strategic ideas we're pursuing

Eight bets. Each is concrete, each connects to something already happening, and none of them is "governance," "R&D area," or "AI strategy."

**1. The one move: project → product.** Adaptive SAG APC already works as a repeatable ~5-month / ~$110k install with a proven ~1–2% throughput uplift and a real reference chain. The deliberate step is to **encapsulate it** — separate the *reusable core* from the *per-site* work — so it deploys faster, cheaper, and by more hands than only ours. Delivery crew → a team that **builds** repeatable products *and* **deploys** them.

**2. We don't invent demand — we arm the engines already running.** Three motions already generate opportunities:
- **Assessments** — the paid gap-analysis → multi-year value roadmap (our area + Stjpe's). We arm it with demos and ready value cases.
- **Division workshops** — full-day, division-level sessions with **Codelco Casa Matriz** in the room (DET, DAND so far). We bring productised demos and proof, and harvest the opportunities named. *(Referred to generically — no personal name on the slide.)*
- **The APC signal** — an *emerging* pull: customers now ask for analytics-ready control (Los Pelambres for SAG APC; Caserones "Fase 3" for flotation). A new signal to ride — **not** a claim that every APC ships with ML.

**3. The ammunition: a one-page value-capture instrument.** Turns ~1–2% throughput into **$/year for the customer** and into **Margin / pipeline for us**. Built once, reused in every assessment, workshop and proposal. No target numbers — it improves the North Star.

**4. A team on two legs: Build and Deploy.** Not an "R&D area." **Build** (Solution Development) turns hard problems and one-off wins into repeatable products/methods. **Deploy** installs via **mixed teams** — Analytics + Simulation + spare APC/Process capacity. **Yesenia** (Simulation engineer with an ML master's, first analytics project going well) is the live proof. Scaling = products a mixed team can install, not five people cloned.

**5. Fund it through projects — and make it accountable.** No R&D budget asked for on day one. Encapsulation rides installs already funded — hardening the reusable core across **Laguna Seca** (now with Support & Continuous Improvement), **Los Colorados (SAG1+SAG2)** and **Andina** — but each core/kit deliverable is a **named, hour-accounted line** with an owner and a date. The instrument is a **one-page tracker** reviewed monthly with Stjpe and Pablo: the review *is* the funding call *and* the roadmap check-in.

**6. Build for where mining runs — OT / URT — and sell interpretability.** The product lives on the OT network via URT (python-socket embedding the ML), not the cloud. We win on the thing a black-box optimiser can't give a failure-intolerant plant: **operators see what it's doing and why.**

**7. Two adjacencies to *explore* — softly, because they're political.** Reconnect with the **Corporate Development Center** around Smart APC Supervisor (feed Chile's field lessons into their roadmap — explore, don't reposition). And a **matrix / spin-off link** to the separate agentic/development team (LLM tools, Experion Cognition) so Chile gains ownership. Introduced gently.

**8. Show the plan has real people behind it.** A small, complementary bench named for exposure — not a deck about the team.

**The scoreboard (the North Star, no target numbers):** **Margin · Project pipeline · Headcount optimisation · Efficiency.**

**Reference resourcing (a typical non-optimised project):** ~5 months · **30%** tech lead + **100%** data scientist + **50%** process engineer (full project) + **20%** APC engineer (last 2 months, integration). This is what productisation compresses.

---

## PART 2 — The chapter, as built (Section 07 · divider + 12 exhibits)

Editorial style continues (PAPER ground, Georgia headlines, ACCENT red rule, the `_masthead` header, the closing "strip"). Each exhibit is a wide 16:9 figure rendered from `chile_kpis_v5.py`.

| # | Exhibit (builder) | The message it carries |
|---|---|---|
| D | *divider* | "The briefing made the case for the market — now the plan to act on it." |
| 1 | `v5_onepager` | The vision to align on: a proven product trapped in a project model; where we stand / the move / the unlock. |
| 2 | `v5_portfolio` | The evidence: portfolio maturity ladder + the Chile account map (deployed → landing → pilot → proposal → evaluation). |
| 3 | `v5_productization` | Where a 5-month install goes (5→3 mo) + the real FTE team mix; funded by hardening the core inside live installs. |
| 4 | `v5_engines` | Three engines already turning (assessments · workshops · the APC signal) converging into a qualified pipeline. |
| 5 | `v5_value_bridge` | The one-page value-capture calculator: inputs → customer $ / our Margin+pipeline; the North-Star chips. |
| 6 | `v5_sales` | **Enable Sales** — what we owe them, and our counterparts (Ignacio Morales · BHP & Codelco; Mario Oestreicher · private). |
| 7 | `v5_operating` | Two legs — Build & Deploy — with mixed teams; Yesenia as the working proof. |
| 8 | `v5_bench` | The five-person bench, named, with complementary strengths (+ mixed-team partners). |
| 9 | `v5_adjacencies` | Two dotted doors to explore: Corporate Dev Center (Smart APC Supervisor) and the agentic/dev team. |
| 10 | `v5_tracker` | The one-page tracker (item · owner · billed-to · expected effect · status) = funding + monthly check-in. |
| 11 | `v5_roadmap` | Short (0–6) / mid (6–18) / long (18–36) horizons, compounding. |
| 12 | `v5_ask` | The ask: align · adopt the instrument · meet monthly + clear two roadblocks. Budget comes later, earned by the tracker. |

---

## Open calls for you (iteration)
- **Naming:** the two legs are labelled **Build / Deploy** (with "Solution Development" as Build's subtitle). Say the word to switch to *Product / Delivery* or another pairing.
- **Numbers:** the value-capture and tracker slides are deliberately number-free pending real figures — current senior-hours-per-install and any pipeline target would let them carry live data.
- **Length:** 12 exhibits is a full chapter; slides 7+8 (operating model + bench) or 9 (adjacencies) can be merged/trimmed if it runs long.
- **Smart APC Supervisor / agentic:** kept deliberately soft per your steer — dial up or down.
