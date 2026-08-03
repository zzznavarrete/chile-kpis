# Advanced Analytics — Operating Plan (v6, standalone IB deck)
### Scaling a project-product portfolio into a repeatable engine · Honeywell Chile

*Current direction. Supersedes the v5 chapter (which was appended to the copper-market deck). v6 is a **standalone**, investment-banking-style, content-dense pack. On-slide copy lives in the exhibits.*

**Built as (current, v3):** `deck/Advanced-Analytics-Operating-Plan-v3.pptx` — 18 slides (cover + contents + 16 dense exhibits). v3 adds a consistent **"3 KEY TAKEAWAYS"** band (numbered, bold lead + sub) at the foot of **every** exhibit — implemented by teaching `_takebar` a list-mode (pass a list of three `(lead, sub)` tuples). Builders in `src/chile_kpis_v6.py`; assembled by `deck/build_deck_v6_3.py` (rebuild: `python3 deck/build_deck_v6_3.py`); PNGs in `deck/assets_v6_3/`.

**Lineage:** v1 `Advanced-Analytics-Operating-Plan.pptx` (`build_deck_v6.py`, 15 exhibits) → v2 `-v2.pptx` (`build_deck_v6_2.py`, adds the Execution playbook Ex 15 + density pass: portfolio Traction col, engines "Becomes", GenAI examples+guardrails, value sensitivity note, sales concrete accounts) → v3 `-v3.pptx` (`build_deck_v6_3.py`, adds the 3-key-takeaways band everywhere).

**Style (per the user's redirect):** action titles that state the conclusion; brand + eyebrow header ("HONEYWELL · ADVANCED ANALYTICS — CHILE") + "Exhibit N"; dense, panel/table-driven bodies; a bottom "so-what" bar on most slides; footnotes. Self-narrating (~80% without a presenter). "Adaptive" used throughout (Adaptive SAG APC / Adaptive Flotation APC / Adaptive Gains). Person-month ≈ 8 h/day × ~21.5 business days ≈ **172 h**.

---

## PART 1 — The strategic ideas (unchanged spine)

1. **Project → product.** Encapsulate Adaptive SAG APC (reusable core vs. per-site) so it deploys faster, cheaper, by more hands. Delivery crew → a team that Builds *and* Deploys.
2. **Arm the engines already running** — Assessments · Division workshops (Codelco **Casa Matriz**, DET/DAND; no personal name) · the **APC signal** (emerging pull: Los Pelambres SAG, Caserones "Fase 3" flotation).
3. **The value-capture one-pager** — turns ~1–2% throughput into customer $ and our Margin/pipeline. Reused everywhere.
4. **Two legs: Build & Deploy** — mixed teams (Analytics + Simulation + spare APC/Process); **Yesenia** is the live proof.
5. **Fund through installs, made accountable** — encapsulation rides Laguna Seca / Los Colorados (SAG1+SAG2) / Andina as tracked deliverables; a one-page tracker (**no owners named**) reviewed monthly with Stjpe & Pablo.
6. **OT/URT + interpretability** — runs where mining runs; trust is the buying criterion.
7. **Frontier bets (soft):** agentic/GenAI (control-room MTTR, status, forecasts; the dev team + Experion Cognition) and reconnecting with the **Corporate Development Center** around Smart APC Supervisor (collaborate, not compete).
8. **Positioning:** we win on trust + proximity (interpretable, OT-deployed, attached to plants we already run), not raw algorithm horsepower.

**North Star (no target numbers):** Margin · Project pipeline · Headcount optimisation · Efficiency.
**Reference resourcing (a typical non-optimised install):** ~5 mo · 30% lead + 100% DS + 50% process eng (full) + 20% APC eng (last 2 mo) ≈ **9.4 person-months** → productized ~3 mo ≈ **5.6 p-mo** (**−40%**, ~1.7× installs/yr, same team).

---

## PART 2 — The 17-slide pack, as built

| # | Exhibit (builder) | Action title / message |
|---|---|---|
| Cover | *native* | Scaling Advanced Analytics — from a portfolio to a repeatable engine |
| Contents | *native* | 7 sections, Ex 1–15 |
| 1 | `v6_plan_on_a_page` | The plan on a page: six moves that turn proven project-products into a scalable engine |
| 2 | `v6_portfolio_engine` | A repeatable project-product engine — Adaptive SAG APC is the proof, not the only product |
| 3 | `v6_momentum` | Momentum spans both majors and three products — the constraint is delivery capacity, not demand |
| 4 | `v6_productization_economics` | Productizing Adaptive SAG APC removes ~40% of the effort per install (9.4 → 5.6 p-mo) |
| 5 | `v6_productization_mechanics` | Separate a build-once reusable core from thin per-site work, on the OT/URT stack |
| 6 | `v6_operating` | Two legs — Build (develops) and Deploy (installs with mixed crews); the bench mapped to each |
| 7 | `v6_engines` | We don't create demand — we convert three engines already running |
| 8 | `v6_sales` | Arm Sales to sell what we solve — Morales (BHP & Codelco), Oestreicher (private) |
| 9 | `v6_value` | One calculator turns a ~1–2% gain into a customer's dollars and our margin (illustrative worked example) |
| 10 | `v6_genai` | Agentic tools compress control-room response — a bounded, measurable extension |
| 11 | `v6_smartapc` | Reconnect with the Corporate Development Center to feed field lessons into Smart APC (collaborate) |
| 12 | `v6_positioning` | We win on trust and proximity — interpretable, OT-deployed, attached to plants we run |
| 13 | `v6_tracker` | Funded inside installs, governed by a one-page tracker (no owners) — no new budget on day one |
| 14 | `v6_roadmap` | Workstream × horizon matrix (0–6 / 6–18 / 18–36) + an "expected value by each stage" payoff band |
| 15 | `v6_execution_matrix` | **Execution playbook** — per dimension: next step · key stakeholders · cadence · main risk · main enabler + operating cadence |
| 16 | `v6_ask` | Align · adopt the tracker · meet monthly · clear two roadblocks (budget earned later) |

---

## Open calls for iteration
- **Density** was pushed up per feedback; can go further on any slide.
- **Numbers** in the economics and value slides are illustrative/derived — swap in real senior-hours-per-install and a real worked value example when available.
- **Naming** of the two legs (Build / Deploy) still adjustable.
- The older `-v5.pptx` (appended chapter) and `-v2-curated.pptx` remain separate tracks.
