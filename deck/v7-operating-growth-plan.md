# Advanced Analytics — Operating & Growth Plan (minimalist)
### The current deck. Pragmatic, ops-manager tone; minimalist, box-free, hairline-structured.

**Built as (current, v3 — the curated cut for Operations Management):** `deck/Advanced-Analytics-Operating-Growth-Plan-v3.pptx` — 23 slides. Builders `src/chile_kpis_v7.py`; assembler `deck/build_deck_v7_3.py` (rebuild: `python3 deck/build_deck_v7_3.py`); PNGs `deck/assets_v7_3/`.

**v3 additions (user feedback round):**
- **`v7_onepager`** — the whole plan on one page, right after the contents (the endgame first, so the detail never overwhelms): 3·2·1 stats (3 products / 2 majors / 1 installed base) → the −40% move → the six lines grouped into **four moves** → the endgame trio.
- **Journey corrected to 2019 origin** — McKinsey & Codelco DET first recommender → 2020–21 Smart APC Supervisor → 2022 Gold Fields first python-socket with adaptive adjustments → 2023 Adaptive SAG APC at Escondida → 2024–25 proven & spreading → 2026 now.
- **`v7_installed_base`** — the golden opportunity: Codelco already runs on our APC (hollow-dot footprint grid, filled = Adaptive today) + Attach / Ride / Open doors.
- **`v7_two_arms`** — development & deployment arms with the exchange loop (products/kits down, field lessons back) and the bench, subtly named per arm.
- **Line-tracker ladder** (`_tracker`) — six numbered dots at the foot of every line-by-line page (and the sales/assessments detail pages, lit at 4), current line lit in its group colour.
- **Four-move grouping** everywhere (`LINE_COLORS`: 1–3 BUILD & DELIVER slate · 4 GROW red · 5 EXPLORE mid · 6 SUSTAIN dark) — on the map, the tracker, and the unified plan's left band.
- **Sales reworded** — "Partner with the key account managers — shared plans, shared proof, shared wins" (no "make it easy").

**Lineage:** v1 lean (15 slides, `build_deck_v7.py`) → v2 richer narrative + vision (20 slides, `build_deck_v7_2.py`) → **v3 curated** (23 slides).

**Narrative arc (v3):** one-pager → journey (2019→) → portfolio → momentum → installed base → why now → why we win → two arms → the core move → six lines (map) → 6 line roadmaps (with tracker) → sales → assessments → unified (grouped) → next steps → the ambition (vision).

**Why this version:** replaces the dense/IB v1–v3 (`Advanced-Analytics-Operating-Plan*.pptx`) after the user asked for a quieter, more pragmatic plan — minimalist visuals, takeaways only where they earn it, per-dimension roadmaps, dedicated Sales + Assessments slides, no names on tasks, a broader title.

**Design language:** box-free; hairline dividers/columns for a "touch more structure"; round milestone dots; restrained colour (ACCENT only for the eyebrow / first dot / the one "signal" line); a single quiet `_signal()` line per slide *only where a point needs underlining* — no mandatory takeaway band.

**Title:** *Advanced Analytics — Operating & Growth Plan* · sub *"How we productize what works, boost adoption through assessments and sales, and scale delivery"* · *Six lines of action · a 12-month path*.

## The 15 slides
| # | Slide | What it does |
|---|---|---|
| Cover · Contents | native | |
| 1 | Where we stand | the portfolio (3 Adaptive products) + momentum, hairline-split; "delivery is the limit, not demand" |
| 2 | The core move | project → product: ~9.4 → 5.6 person-months, **−40%**, ~1.7× installs (172 h/person-month) |
| 3 | The six lines of action | the map — six lines, one line each |
| 4–9 | **Line 1–6 roadmaps** | `v7_line_roadmap`, phased **1–3 / 3–6 / 6–12 months**, three actions + a "BY THEN" outcome per phase, one "on track when" line. Lines: Portfolio · Productize · Operating model · Go-to-market · Frontier · Funding & cadence. *No persons assigned.* |
| 10 | Sales channel | actions for the team to connect with & support the KAMs (Ignacio Morales · Mario Oestreicher), phased |
| 11 | Assessments | a pragmatic Before / During / After playbook to turn assessments into adopted AA work |
| 12 | The plan, unified | six lines × three horizons, one page |
| 13 | Next steps | align · adopt the one-page tracker · clear two blockers · North Star |

## Horizons
Per-dimension roadmaps use **1–3 / 3–6 / 6–12 months** (not the old 0–6 / 6–18 / 18–36).

## Open for iteration
- Any line's phases/actions can be re-scoped; give me the real dates/targets and I'll drop them in.
- Sales & Assessments can gain a second slide each if you want more depth.
- The strategy rationale (the "why" behind each line) still lives in `deck/v6-operating-plan.md`.
