"""Chile KPIs — v6 builders: the Advanced Analytics operating-plan deck.

A STANDALONE, investment-banking-style deck (content-dense, self-narrating,
action titles) for scaling the Advanced Analytics team (Honeywell Chile) from a
project-product portfolio into a repeatable engine. Reuses the editorial palette
and fonts from chile_kpis_helpers, but with an IB header (brand + eyebrow +
action title) and denser, panel-driven exhibits.

Every builder returns a Figure at (12.8, 6.55).
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, FancyBboxPatch, Circle, FancyArrowPatch

from chile_kpis_helpers import (
    INK, SECOND, MUTED, HAIR, PAPER, ACCENT, SLATE, SLATE_LT, SERIF, SANS, _ink_on,
)

FW, FH = 12.8, 6.55
BRAND = "HONEYWELL  ·  ADVANCED ANALYTICS — CHILE"
RED_FACE, RED_EDGE = "#f7ecec", "#e6c9c9"
SLATE_FACE = "#eef0f0"
INK_DK = "#33505d"
PM_HOURS = 172          # a person-month ≈ 8 h/day × ~21.5 business days


# ---- shared primitives ------------------------------------------------------
def _wide():
    fig = plt.figure(figsize=(FW, FH))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
    return fig, ax


def _node(ax, x0, y0, w, h, face, edge=HAIR, lw=0.8):
    ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0,rounding_size=1.2",
                 facecolor=face, edgecolor=edge, lw=lw, zorder=3, mutation_aspect=0.6))


def _head(fig, kicker, title, exhibit=None, subtitle=None):
    """IB header: brand line + red rule + eyebrow + action title (1–2 lines).

    Positions are fixed in inches-from-top so every slide's header aligns.
    `title` is a string or a list of up to two lines (the slide's conclusion)."""
    H, W = fig.get_figheight(), fig.get_figwidth()
    x0, x1 = 0.035, 0.965
    yf = lambda inch: 1 - inch / H
    fig.text(x0, yf(0.20), BRAND, family=SANS, fontsize=7.5, color=MUTED, fontweight="bold", va="center")
    if exhibit is not None:
        fig.text(x1, yf(0.20), exhibit, family=SANS, fontsize=7.5, color=MUTED, va="center", ha="right")
    fig.add_artist(plt.Line2D([x0, x1], [yf(0.34), yf(0.34)], color=ACCENT, lw=2.4,
                              transform=fig.transFigure, clip_on=False))
    fig.text(x0, yf(0.56), kicker.upper(), family=SANS, fontsize=9, color=ACCENT, fontweight="bold", va="center")
    lines = title if isinstance(title, (list, tuple)) else [title]
    for j, ln in enumerate(lines):
        fig.text(x0, yf(0.86 + j * 0.30), ln, family=SERIF, fontsize=15, color=INK, fontweight="bold", va="center")
    if subtitle:
        yb = 0.86 + len(lines) * 0.30
        fig.text(x0, yf(yb), subtitle, family=SERIF, fontsize=9.5, color=SECOND, style="italic", va="center")


def _takebar(fig, ax, L, R, lead, body, accent=SLATE, face=SLATE_FACE, edge=SLATE_LT, y0=3.0, h=9.5):
    """Foot band. If `body` is a list of 3 (lead, sub) tuples, render a
    numbered '3 key takeaways' strip; otherwise the legacy single 'so-what'."""
    if isinstance(body, (list, tuple)):
        H = 12.0
        _node(ax, L - 0.3, 3.0, (R - L) + 0.6, H, face, edge=edge, lw=0.9)
        ax.plot([L + 1.3, L + 1.3], [4.2, 13.8], color=accent, lw=2.6, solid_capstyle="butt", zorder=4)
        ax.text(L + 3.0, 12.7, "KEY TAKEAWAYS", family=SANS, fontsize=7.2, color=accent, fontweight="bold", va="center")
        cw = (R - L - 4.0) / 3.0
        for k, (tl, ts) in enumerate(body):
            x = L + 3.0 + k * cw
            if k > 0:
                ax.plot([x - 1.6, x - 1.6], [4.6, 10.4], color=edge, lw=0.8, zorder=4)
            ax.text(x, 8.9, str(k + 1), family=SERIF, fontsize=13, color=accent, fontweight="bold", va="center")
            ax.text(x + 3.4, 9.2, tl, family=SERIF, fontsize=8.7, color=INK, fontweight="bold", va="center")
            ax.text(x + 3.4, 5.9, ts, family=SANS, fontsize=6.9, color=SECOND, va="center")
        return
    _node(ax, L - 0.3, y0, (R - L) + 0.6, h, face, edge=edge, lw=0.9)
    ax.plot([L + 1.3, L + 1.3], [y0 + 1.4, y0 + h - 1.4], color=accent, lw=2.6, solid_capstyle="butt", zorder=4)
    ax.text(L + 3.0, y0 + h - 3.2, lead, family=SANS, fontsize=8, color=accent, fontweight="bold", va="center")
    ax.text(L + 3.0, y0 + h - 6.4, body, family=SERIF, fontsize=10.5, color=INK, va="center")


def _foot(fig, text):
    fig.text(0.965, 0.011, text, family=SANS, fontsize=6.6, color=MUTED, ha="right")


def _chip(ax, x0, y0, w, h, text, face="#ffffff", edge=SLATE_LT, tcol=SLATE, fs=8.2, bold=True):
    _node(ax, x0, y0, w, h, face, edge=edge, lw=0.9)
    ax.text(x0 + w / 2, y0 + h / 2, text, family=SANS, fontsize=fs, color=tcol,
            fontweight=("bold" if bold else "normal"), ha="center", va="center")


# =============================================================================
#  Executive summary — the plan on a page (multi-front)
# =============================================================================
def v6_plan_on_a_page():
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "Executive summary",
          "The plan on a page: six moves that turn proven project-products into a scalable engine",
          exhibit="Exhibit 1")

    ax.text(L, 76.0,
            "Situation — one repeatable engine has already shipped three Adaptive project-products (flagship Adaptive SAG APC: ~1–2% throughput, five accounts).",
            family=SANS, fontsize=8.2, color=SECOND, va="center")
    ax.text(L, 72.8,
            "Complication — each install is still hand-built, and the plan's other fronts are under-exploited. The six moves below address that, as one plan.",
            family=SANS, fontsize=8.2, color=SECOND, va="center")

    pillars = [
        ("01", "PORTFOLIO", ["Three project-products from one", "engine — SAG APC is the proof,", "not the whole story."],
         "Adaptive SAG · Flotation · Gains", "Manage the engine as the asset."),
        ("02", "PRODUCTIZE", ["Split a build-once reusable core", "from thin per-site work, on the", "OT / URT stack."],
         "~5 to 3 mo · −40% effort / install", "Extract core v1 in live installs."),
        ("03", "OPERATING MODEL", ["Two legs — a Build team that", "develops, a Deploy motion that", "installs with mixed crews."],
         "Build vs Deploy · Yesenia proves it", "Protect build time; train implementers."),
        ("04", "GO-TO-MARKET", ["Convert three engines already", "running, and arm Sales to sell", "what we solve."],
         "Assessments · Workshops · APC pull", "Ship the value-capture calculator."),
        ("05", "FRONTIER BETS", ["Extend the engine — agentic tools", "in the control room, and reconnect", "Smart APC with Corporate Dev."],
         "GenAI (MTTR, status) · Smart APC", "Scope one PoC; open the conversation."),
        ("06", "FUNDING & CADENCE", ["Fund inside installs already sold;", "govern with a one-page tracker", "and a monthly review."],
         "No new budget · monthly check-in", "Stand up the tracker with Stjpe & Pablo."),
    ]
    colw = (R - L) / 3.0
    cw = colw - 2.0
    rows_y = [48.5, 26.0]                      # top-left y of each row of cards
    ch = 22.0
    for i, (num, name, whats, punch, near) in enumerate(pillars):
        r, c = divmod(i, 3)
        x0 = L + c * colw
        y0 = rows_y[r]
        _node(ax, x0, y0, cw, ch, PAPER, edge=HAIR, lw=0.9)
        ax.text(x0 + 2.0, y0 + ch - 3.4, num, family=SERIF, fontsize=13, color=SLATE_LT, fontweight="bold", va="center")
        ax.text(x0 + 7.5, y0 + ch - 3.6, name, family=SERIF, fontsize=10.5, color=INK, fontweight="bold", va="center")
        for j, w in enumerate(whats):
            ax.text(x0 + 2.0, y0 + ch - 7.6 - j * 2.5, w, family=SANS, fontsize=7.4, color=SECOND, va="center")
        ax.plot([x0 + 2.0, x0 + 5.4], [y0 + 6.5, y0 + 6.5], color=ACCENT, lw=1.8, solid_capstyle="butt")
        ax.text(x0 + 2.0, y0 + 4.4, punch, family=SANS, fontsize=7.8, color=ACCENT, fontweight="bold", va="center")
        ax.text(x0 + 2.0, y0 + 1.9, "Near-term:  " + near, family=SANS, fontsize=6.9, color=MUTED, style="italic", va="center")

    _takebar(fig, ax, L, R, "KEY TAKEAWAYS",
             [("A proven engine, not one product", "three Adaptive products, one repeatable method"),
              ("Bottleneck is delivery, not demand", "momentum already spans both majors"),
              ("Multi-front and self-funding", "six moves; the ask is align + a monthly tracker")])

    _foot(fig, "Advanced Analytics — Honeywell Chile · internal working view, July 2026 · figures illustrative / derived")
    return fig


# =============================================================================
#  Productization economics — the punchline
# =============================================================================
def v6_productization_economics():
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "The core opportunity · productize to scale",
          "Productizing Adaptive SAG APC removes ~40% of the effort per install — the same team delivers materially more",
          exhibit="Exhibit 4")

    # resourcing model (person-months), derived from the stated project shape
    # role, FTE%, months today, months productised
    roles = [
        ("Data scientist",   1.00, 5.0, 3.0),
        ("Process engineer",  0.50, 5.0, 3.0),
        ("Technical lead",    0.30, 5.0, 3.0),
        ("APC engineer (integration)", 0.20, 2.0, 1.2),
    ]
    pm_today = sum(f * m for _, f, m, _ in roles)          # 9.4
    pm_prod  = sum(f * mp for _, f, _, mp in roles)        # ~5.64

    def panel(x0, title, sub, monthscol, total, col):
        _node(ax, x0, 34, 41.5, 40, PAPER, edge=HAIR, lw=0.9)
        ax.text(x0 + 2.2, 71.0, title, family=SERIF, fontsize=11, color=INK, fontweight="bold", va="center")
        ax.text(x0 + 2.2, 67.6, sub, family=SANS, fontsize=7.6, color=MUTED, style="italic", va="center")
        ax.text(x0 + 2.2, 63.3, "ROLE", family=SANS, fontsize=6.8, color=MUTED, fontweight="bold", va="center")
        ax.text(x0 + 27.5, 63.3, "FTE", family=SANS, fontsize=6.8, color=MUTED, fontweight="bold", va="center", ha="center")
        ax.text(x0 + 38.5, 63.3, "P-MO", family=SANS, fontsize=6.8, color=MUTED, fontweight="bold", va="center", ha="right")
        ax.plot([x0 + 2.2, x0 + 39.3], [61.6, 61.6], color=HAIR, lw=0.8)
        yy = 58.5
        for name, fte, m, mp in roles:
            months = m if monthscol == "today" else mp
            pm = fte * months
            ax.text(x0 + 2.2, yy, name, family=SANS, fontsize=7.6, color=INK, va="center")
            ax.text(x0 + 27.5, yy, f"{int(fte*100)}%", family=SANS, fontsize=7.6, color=SECOND, va="center", ha="center")
            ax.text(x0 + 38.5, yy, f"{pm:.1f}", family=SERIF, fontsize=9, color=col, fontweight="bold", va="center", ha="right")
            yy -= 4.6
        ax.plot([x0 + 2.2, x0 + 39.3], [yy + 2.0, yy + 2.0], color=HAIR, lw=0.8)
        ax.text(x0 + 2.2, yy - 1.4, "TOTAL EFFORT / INSTALL", family=SANS, fontsize=7.4, color=INK, fontweight="bold", va="center")
        ax.text(x0 + 38.5, yy - 1.4, f"{total:.1f} p-mo", family=SERIF, fontsize=12.5, color=col, fontweight="bold", va="center", ha="right")
        ax.text(x0 + 2.2, yy - 4.6, f"≈ {int(round(total*PM_HOURS)):,} hours  ·  ~{5 if monthscol=='today' else 3} months elapsed",
                family=SANS, fontsize=7.2, color=MUTED, style="italic", va="center")

    panel(L, "TODAY — A TYPICAL INSTALL", "hand-built, ~5 months", "today", pm_today, INK)
    panel(53.5, "PRODUCTIZED — THE TARGET", "reusable core + thin per-site, ~3 months", "prod", pm_prod, SLATE)

    # centre arrow
    ax.add_patch(FancyArrowPatch((46.5, 54), (53.0, 54), arrowstyle="-|>", mutation_scale=15,
                 color=ACCENT, lw=2.4, zorder=5))

    # punch callouts row
    pm_freed = pm_today - pm_prod
    mult = pm_today / pm_prod
    callouts = [
        (f"−{round((1-pm_prod/pm_today)*100)}%", "effort per install", ACCENT),
        (f"~{pm_freed:.1f}", "person-months freed / install", INK),
        (f"~{mult:.1f}×", "installs a year, same 5-person team", SLATE),
        ("~3 mo", "elapsed, from 5 — faster revenue", INK),
    ]
    cw = (R - L - 3 * 2.5) / 4
    for k, (big, lab, col) in enumerate(callouts):
        x0 = L + k * (cw + 2.5)
        _node(ax, x0, 17.5, cw, 13.5, "#ffffff", edge=SLATE_LT, lw=0.9)
        ax.text(x0 + cw / 2, 26.5, big, family=SERIF, fontsize=19, color=col, fontweight="bold", ha="center", va="center")
        ax.text(x0 + cw / 2, 20.6, lab, family=SANS, fontsize=7.3, color=SECOND, ha="center", va="center")

    _takebar(fig, ax, L, R, "THE READ",
             [("~40% less effort per install", "9.4 down to 5.6 person-months"),
              ("Same team, ~1.7× the installs", "capacity is the lever, not headcount"),
              ("Faster revenue, higher margin", "elapsed time 5 down to 3 months")])
    _foot(fig, "Illustrative / derived from the stated project shape (30% lead · 100% DS · 50% process eng, full project; 20% APC eng, last 2 mo). Person-month ≈ 8 h/day × ~21.5 business days ≈ 172 h.")
    return fig


def _stagepill(ax, x, y, label, tint):
    w = 2.0 + len(label) * 1.02
    ax.add_patch(FancyBboxPatch((x, y - 1.6), w, 3.2, boxstyle="round,pad=0,rounding_size=0.7",
                 facecolor=tint, edgecolor="none", zorder=3))
    ax.text(x + w / 2, y, label, family=SANS, fontsize=6.8, color=_ink_on(tint),
            fontweight="bold", ha="center", va="center", zorder=4)


# =============================================================================
#  Portfolio as an engine
# =============================================================================
def v6_portfolio_engine():
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "Where we stand · the portfolio",
          "We run a repeatable project-product engine — Adaptive SAG APC is the proven flagship, not the only product",
          exhibit="Exhibit 2")

    # product table
    cols = [("PRODUCT", L), ("WHAT IT OPTIMISES", 25), ("PROVEN RESULT", 46), ("TRACTION", 64), ("MATURITY", 82)]
    for name, x in cols:
        ax.text(x, 73.0, name, family=SANS, fontsize=7.0, color=ACCENT, fontweight="bold", va="center")
    ax.plot([L, R], [71.0, 71.0], color=INK, lw=0.9)
    rows = [
        ("Adaptive SAG APC", "the flagship",
         ["SAG mill throughput —", "maps the power/pressure relation"],
         "+1–2% throughput above APC", ["Escondida ×3, Andina;", "3 sites in pipeline"], "Proven · productizing", SLATE, 0.95),
        ("Adaptive Flotation APC", "emerging",
         ["Flotation recovery & stability", "on the concentrator's cells"],
         "'Lite' scope in 5.5 wks vs ~5 mo", ["Escondida — 2 lines;", "Caserones signal"], "Emerging · 2nd install", "#6d8894", 0.5),
        ("Adaptive Gains", "early",
         ["Keeps APC controllers tuned —", "autonomous gain adaptation"],
         "Sustains control performance", ["A few installs,", "riding SAG/Flotation"], "Early · few installs", SLATE_LT, 0.2),
    ]
    yy = 65.0
    for name, tag, what, result, traction, maturity, col, frac in rows:
        ax.text(L, yy + 1.4, name, family=SERIF, fontsize=11, color=INK, fontweight="bold", va="center")
        ax.text(L, yy - 2.2, tag, family=SANS, fontsize=6.8, color=MUTED, style="italic", va="center")
        for j, w in enumerate(what):
            ax.text(25, yy + 1.6 - j * 3.0, w, family=SANS, fontsize=7.5, color=SECOND, va="center")
        ax.text(46, yy, result, family=SANS, fontsize=8.0, color=INK, fontweight="bold", va="center")
        for j, t in enumerate(traction):
            ax.text(64, yy + 1.6 - j * 3.0, t, family=SANS, fontsize=7.3, color=SECOND, va="center")
        # maturity mini-bar
        ax.add_patch(Rectangle((82, yy - 0.9), 11.5, 1.8, facecolor="#e8eaea", edgecolor="none", zorder=2))
        ax.add_patch(Rectangle((82, yy - 0.9), 11.5 * frac, 1.8, facecolor=col, edgecolor="none", zorder=3))
        ax.text(82, yy + 3.2, maturity, family=SANS, fontsize=7.0, color=col if col != SLATE_LT else SLATE, fontweight="bold", va="center")
        ax.plot([L, R], [yy - 5.2, yy - 5.2], color=HAIR, lw=0.7)
        yy -= 11.0

    # one-line portfolio summary
    ax.text(L, 34.5, "ACROSS THE THREE", family=SANS, fontsize=7.4, color=MUTED, fontweight="bold", va="center")
    ax.text(L + 20, 34.5, "3 Adaptive products  ·  ~5 accounts, both majors + private  ·  +1–2% proven  ·  one method behind all of them",
            family=SERIF, fontsize=9.3, color=INK, va="center")

    # the engine (how products are born)
    ax.text(L, 28.5, "THE ENGINE — HOW EACH PRODUCT IS BORN", family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")
    steps = ["Unsolved process problem", "Custom ML solution, in the field", "Hardened & documented", "Repeatable Adaptive product"]
    sx = [L, 27, 51, 74]
    sw = 21.5
    for i, (x, s) in enumerate(zip(sx, steps)):
        _node(ax, x, 18.5, sw, 7.0, PAPER, edge=SLATE_LT, lw=0.9)
        ax.text(x + sw / 2, 22.0, s, family=SANS, fontsize=7.6, color=INK, ha="center", va="center")
        if i < len(steps) - 1:
            ax.add_patch(FancyArrowPatch((x + sw + 0.3, 22.0), (sx[i + 1] - 0.3, 22.0),
                         arrowstyle="-|>", mutation_scale=10, color=ACCENT, lw=1.6, zorder=5))

    _takebar(fig, ax, L, R, "THE ASSET",
             [("The asset is the engine", "it makes interpretable, OT-deployable products"),
              ("SAG APC is proof, not the ceiling", "Flotation and Gains follow the same method"),
              ("Demand outruns delivery", "~5 accounts, both majors plus private")])
    _foot(fig, "Advanced Analytics — Honeywell Chile · internal working view · results as reported by the team")
    return fig


# =============================================================================
#  Momentum & account map
# =============================================================================
def v6_momentum():
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "Where we stand · momentum",
          "Momentum spans both majors and three products — the constraint is delivery capacity, not demand",
          exhibit="Exhibit 3")

    # KPI band
    kpis = [("2", "majors engaged (BHP · Codelco)"), ("4", "sites live or landing"),
            ("4+", "sites in the pipeline"), ("3", "Adaptive products in the field")]
    kw = (R - L) / 4
    for i, (v, lab) in enumerate(kpis):
        x = L + i * kw
        if i > 0:
            ax.plot([x - 1.5, x - 1.5], [66, 74], color=HAIR, lw=0.8)
        ax.text(x, 72.0, v, family=SERIF, fontsize=20, color=ACCENT, fontweight="bold", va="center")
        ax.text(x + 7.5, 72.4, lab, family=SANS, fontsize=7.6, color=SECOND, va="center")
    ax.plot([L, R], [63.5, 63.5], color=INK, lw=0.9)

    # account table
    cols = [("SITE", L), ("OPERATOR", 30), ("ADAPTIVE PRODUCT", 46), ("STAGE", 67), ("NOTE", 82)]
    for name, x in cols:
        ax.text(x, 61.0, name, family=SANS, fontsize=6.8, color=ACCENT, fontweight="bold", va="center")
    ax.plot([L, R], [59.3, 59.3], color=HAIR, lw=0.8)
    D, M, LT, VL = SLATE, "#6d8894", "#9db2ba", "#c3d0d5"
    rows = [
        ("Escondida · Laguna Seca", "BHP", "Adaptive SAG APC", "Deployed", D, "now Support & C.I. · many improvements"),
        ("Escondida · Laguna Seca", "BHP", "Adaptive Flotation APC", "Deployed", D, "'Lite' — Line 2, extending to Line 1"),
        ("Escondida · Los Colorados", "BHP", "Adaptive SAG APC", "Deploying", M, "SAG1 + SAG2, in progress"),
        ("Codelco Andina", "Codelco", "Adaptive SAG APC", "Landing", M, "first deployment"),
        ("Los Pelambres", "Antofagasta", "Adaptive SAG APC", "Pilot", LT, "asked for analytics-ready control"),
        ("Collahuasi", "Glencore · Anglo", "Adaptive SAG APC", "Proposal", VL, "—"),
        ("El Teniente", "Codelco", "Adaptive SAG APC", "Evaluation", VL, "value-capture study"),
        ("Caserones", "private", "Adaptive Flotation APC", "Signal", VL, "'Fase 3' flotation request"),
    ]
    yy = 56.5
    for site, op, prod, stage, tint, note in rows:
        ax.text(L, yy, site, family=SANS, fontsize=7.8, color=INK, fontweight="bold", va="center")
        ax.text(30, yy, op, family=SANS, fontsize=7.4, color=SECOND, va="center")
        ax.text(46, yy, prod, family=SANS, fontsize=7.4, color=SECOND, va="center")
        _stagepill(ax, 67, yy, stage, tint)
        ax.text(82, yy, note, family=SANS, fontsize=7.2, color=MUTED, style="italic", va="center")
        ax.plot([L, R], [yy - 2.7, yy - 2.7], color=HAIR, lw=0.6)
        yy -= 5.2

    _takebar(fig, ax, L, R, "THE READ",
             [("Reference chain already dense", "4 sites live or landing, 4+ in pipeline"),
              ("Both majors engaged", "BHP and Codelco, across three products"),
              ("Prove once, sell the cluster", "one plant makes the neighbours viable")])
    _foot(fig, "Advanced Analytics — Honeywell Chile · pipeline stage is the team's current read, July 2026")
    return fig


# =============================================================================
#  Productization mechanics
# =============================================================================
def v6_productization_mechanics():
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "The core opportunity · how",
          "The lever: separate a build-once reusable core from thin per-site work, on the OT / URT stack",
          exhibit="Exhibit 5")

    # left: reusable core box
    _node(ax, L, 40, 44, 34, SLATE_FACE, edge=SLATE_LT, lw=1.0)
    ax.text(L + 2.2, 70.5, "REUSABLE CORE", family=SERIF, fontsize=11, color=INK, fontweight="bold", va="center")
    ax.text(L + 2.2, 67.2, "built once · versioned · amortised across every install", family=SANS, fontsize=7.2, color=SLATE, style="italic", va="center")
    core = ["Power/pressure model family (the Adaptive method)",
            "URT + python-socket integration pattern (OT-native)",
            "Standard levantamiento (data survey) template",
            "Commissioning playbook & acceptance tests",
            "Alarm, fallback & operator hand-back logic"]
    for j, c in enumerate(core):
        ax.add_patch(Rectangle((L + 2.4, 62.0 - j * 4.0 - 0.3), 1.0, 0.5, facecolor=ACCENT, edgecolor="none", zorder=4))
        ax.text(L + 4.6, 62.0 - j * 4.0, c, family=SANS, fontsize=7.7, color=INK, va="center")

    # per-site box (thin)
    _node(ax, L, 26, 44, 11, PAPER, edge=HAIR, lw=0.9)
    ax.text(L + 2.2, 33.5, "PER-SITE — the only part that repeats", family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")
    ax.text(L + 2.2, 29.6, "Tag mapping · plant-specific tuning · local constraints & sign-off",
            family=SANS, fontsize=7.6, color=SECOND, va="center")

    # right: where it hardens + OT/URT
    RX = 52
    ax.text(RX, 70.5, "WHERE THE CORE HARDENS NOW", family=SANS, fontsize=8, color=ACCENT, fontweight="bold", va="center")
    hard = [("Escondida · Laguna Seca", "monitored by Support & C.I. — many improvements folded back in"),
            ("Escondida · Los Colorados", "SAG1 + SAG2 in progress — second reuse of the core"),
            ("Codelco Andina", "landing now — the extraction vehicle for core v1")]
    yy = 65.5
    for site, note in hard:
        ax.add_patch(Circle((RX + 0.7, yy + 0.4), 0.8, facecolor=SLATE, edgecolor="none", zorder=4))
        ax.text(RX + 3.0, yy + 1.2, site, family=SERIF, fontsize=9.5, color=INK, fontweight="bold", va="center")
        ax.text(RX + 3.0, yy - 1.8, note, family=SANS, fontsize=7.3, color=SECOND, va="center")
        yy -= 7.5
    ax.plot([RX, R], [42.5, 42.5], color=HAIR, lw=0.8)
    ax.text(RX, 39.0, "IT MUST RUN WHERE MINING RUNS", family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")
    ax.text(RX, 35.2, "On the OT network via URT (a python-socket embeds the ML in the", family=SANS, fontsize=7.8, color=SECOND, va="center")
    ax.text(RX, 32.4, "controller) — not the cloud. That constraint is also the moat:", family=SANS, fontsize=7.8, color=SECOND, va="center")
    ax.text(RX, 29.6, "OT-native + interpretable earns trust on a failure-intolerant plant.", family=SANS, fontsize=7.8, color=INK, fontweight="bold", va="center")

    _takebar(fig, ax, L, R, "HOW WE FUND IT",
             [("One core, built once", "models + URT kit + playbook, versioned"),
              ("Only the per-site layer repeats", "tag mapping, tuning, sign-off"),
              ("Funded inside live installs", "hardened at Laguna Seca, Los Colorados, Andina")],
             accent=ACCENT, face=RED_FACE, edge=RED_EDGE)
    _foot(fig, "Advanced Analytics — Honeywell Chile · internal working view")
    return fig


# =============================================================================
#  Operating model + the bench
# =============================================================================
def v6_operating():
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "Operating model",
          "Two legs — a Build team that develops the products, a Deploy motion that installs them with mixed crews",
          exhibit="Exhibit 6")

    def leg(x0, tag, name, desc, people):
        _node(ax, x0, 30, 44, 44, PAPER, edge=HAIR, lw=0.9)
        ax.plot([x0 + 2.2, x0 + 5.6], [70.6, 70.6], color=ACCENT, lw=2, solid_capstyle="butt")
        ax.text(x0 + 2.2, 68.0, tag, family=SANS, fontsize=8, color=ACCENT, fontweight="bold", va="center")
        ax.text(x0 + 2.2, 64.2, name, family=SERIF, fontsize=12.5, color=INK, fontweight="bold", va="center")
        for j, d in enumerate(desc):
            ax.text(x0 + 2.2, 60.2 - j * 2.7, d, family=SANS, fontsize=7.6, color=SECOND, va="center")
        ax.text(x0 + 2.2, 50.5, "WHO", family=SANS, fontsize=6.8, color=MUTED, fontweight="bold", va="center")
        for j, (who, role) in enumerate(people):
            ax.text(x0 + 2.2, 46.8 - j * 4.0, who, family=SANS, fontsize=8.2, color=INK, fontweight="bold", va="center")
            ax.text(x0 + 20.5, 46.8 - j * 4.0, role, family=SANS, fontsize=7.3, color=SECOND, va="center")

    leg(L, "BUILD", "Solution Development",
        ["Turn hard problems and one-off wins into", "repeatable products: reusable core, URT kit,", "'Lite' tiers, and the next Adaptive solutions."],
        [("Nicolás Grágeda", "creative spearhead"), ("Louise Schmidt", "engineering craft · Git, productisation"), ("Nicolás Neira", "direction · roadmap")])
    leg(52, "DEPLOY", "Delivery at the plant",
        ["Install the productised solutions at sites via", "mixed teams — Analytics with Simulation and", "spare APC / Process capacity as implementers."],
        [("José Rojas", "senior deputy · owns customer delivery"), ("Rafael Berrios", "reliable execution"), ("+ implementer pool", "Simulation · APC · Process")])

    # proof strip (Yesenia) spanning bottom-mid, above takebar
    _node(ax, L - 0.3, 15.5, (R - L) + 0.6, 11.5, SLATE_FACE, edge=SLATE_LT, lw=0.9)
    ax.text(L + 2.0, 24.0, "ALREADY WORKING — THE MIXED-TEAM MODEL IS REAL", family=SANS, fontsize=7.6, color=SLATE, fontweight="bold", va="center")
    ax.text(L + 2.0, 20.2, "Yesenia — a Simulation engineer with an ML master's, on her first analytics project — is delivering well on a live",
            family=SERIF, fontsize=9.6, color=INK, va="center")
    ax.text(L + 2.0, 17.4, "Adaptive SAG APC install: proof that spare area capacity can implement what the core team builds.",
            family=SERIF, fontsize=9.6, color=INK, va="center")

    _takebar(fig, ax, L, R, "HOW WE SCALE",
             [("Two legs: Build and Deploy", "the five build; mixed teams install"),
              ("Scale is not headcount", "products a mixed team can install"),
              ("Already proven", "Yesenia — Simulation + ML — on a live install")])
    _foot(fig, "Advanced Analytics — Honeywell Chile · roles reflect current strengths, not a formal org chart")
    return fig


# =============================================================================
#  Go-to-market engines
# =============================================================================
def v6_engines():
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "Go-to-market · demand",
          "We don't create demand — we convert three engines already running inside the business",
          exhibit="Exhibit 7")

    engines = [
        ("ASSESSMENTS", "paid gap-analysis, then a roadmap",
         ["Our area + Stjpe's run a paid study that", "names a customer's gaps and lays out a", "multi-year value roadmap."],
         ["Ready demos + quantified value cases", "so gaps map onto Adaptive products."],
         ["A funded, multi-year roadmap", "of Adaptive projects"]),
        ("DIVISION WORKSHOPS", "full-day, division-level",
         ["Whole-division days with key people and", "Codelco Casa Matriz — DET and DAND", "held so far, more to come."],
         ["Productised demos and proof; we", "harvest the opportunities named."],
         ["Named opportunities, worked", "into qualified pipeline"]),
        ("THE APC SIGNAL", "an emerging pull",
         ["Customers now ask for analytics-ready", "control — Los Pelambres (SAG APC),", "Caserones 'Fase 3' (flotation)."],
         ["An Adaptive layer ready to attach", "to the control base being sold."],
         ["Analytics attached to the", "next control sale"]),
    ]
    cx = [L, 35.2, 65.5]
    cw = 29
    for x0, (name, sub, what, sup, becomes) in zip(cx, engines):
        _node(ax, x0, 30, cw, 44, PAPER, edge=HAIR, lw=0.9)
        ax.plot([x0 + 2.0, x0 + 5.4], [70.6, 70.6], color=ACCENT, lw=2, solid_capstyle="butt")
        ax.text(x0 + 2.0, 68.2, name, family=SERIF, fontsize=10.5, color=INK, fontweight="bold", va="center")
        ax.text(x0 + 2.0, 64.9, sub, family=SANS, fontsize=7.2, color=ACCENT, style="italic", va="center")
        for j, w in enumerate(what):
            ax.text(x0 + 2.0, 61.4 - j * 2.6, w, family=SANS, fontsize=7.3, color=SECOND, va="center")
        ax.plot([x0 + 2.0, x0 + cw - 2.0], [52.3, 52.3], color=HAIR, lw=0.7)
        ax.text(x0 + 2.0, 49.9, "WE SUPPLY", family=SANS, fontsize=6.8, color=SLATE, fontweight="bold", va="center")
        for j, s in enumerate(sup):
            ax.text(x0 + 2.0, 46.6 - j * 2.6, s, family=SANS, fontsize=7.3, color=INK, va="center")
        ax.plot([x0 + 2.0, x0 + cw - 2.0], [40.0, 40.0], color=HAIR, lw=0.7)
        ax.text(x0 + 2.0, 37.6, "BECOMES", family=SANS, fontsize=6.8, color=ACCENT, fontweight="bold", va="center")
        for j, b in enumerate(becomes):
            ax.text(x0 + 2.0, 34.3 - j * 2.6, b, family=SANS, fontsize=7.3, color=SECOND, va="center")

    # converge to pipeline node
    BUS = 27.0
    for x0 in cx:
        cxx = x0 + cw / 2
        ax.plot([cxx, cxx], [30, BUS], color=MUTED, lw=1.0, zorder=1)
    ax.plot([cx[0] + cw / 2, cx[-1] + cw / 2], [BUS, BUS], color=MUTED, lw=1.0, zorder=1)
    ax.plot([50, 50], [BUS, 24.0], color=MUTED, lw=1.0, zorder=1)
    _node(ax, 30, 16.5, 40, 7.5, SLATE_FACE, edge=SLATE_LT, lw=0.9)
    ax.text(50, 21.6, "A QUALIFIED PROJECT PIPELINE", family=SANS, fontsize=8, color=SLATE, fontweight="bold", ha="center", va="center")
    ax.text(50, 18.6, "feeds Margin · pipeline · headcount on funded work", family=SANS, fontsize=7.4, color=SECOND, style="italic", ha="center", va="center")

    _takebar(fig, ax, L, R, "OUR JOB",
             [("We convert, not prospect", "three engines already run the demand"),
              ("Every touch is armed", "demos plus the value-capture page"),
              ("It lands as pipeline", "the metric the org already watches")])
    _foot(fig, "Advanced Analytics — Honeywell Chile · internal working view")
    return fig


# =============================================================================
#  Sales synergy
# =============================================================================
def v6_sales():
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "Go-to-market · sales",
          "We arm Sales to sell what we solve — through two key-account managers already covering the market",
          exhibit="Exhibit 8")

    # what we owe sales
    ax.text(L, 71.5, "WHAT OPERATIONS MANAGEMENT OWES SALES", family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")
    dos = ["Plain-language framing of the problem each Adaptive product solves",
           "Ready demos and value-capture one-pagers they can put in front of a customer",
           "Joint account planning — we bring the technical read, they own the relationship"]
    yy = 66.5
    for d in dos:
        ax.add_patch(Rectangle((L, yy - 0.3), 1.0, 0.5, facecolor=ACCENT, edgecolor="none", zorder=3))
        ax.text(L + 2.2, yy, d, family=SANS, fontsize=8.4, color=INK, va="center")
        yy -= 4.6

    # the joint motion (3 steps)
    ax.text(L, 50.5, "THE JOINT MOTION", family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")
    steps = ["We frame & quantify the problem", "Sales opens & owns the relationship", "We co-deliver — win, then expand"]
    sx = [L, 33, 63]
    sw = 27
    for i, (x, s) in enumerate(zip(sx, steps)):
        _node(ax, x, 40, sw, 6.5, SLATE_FACE, edge=SLATE_LT, lw=0.9)
        ax.text(x + sw / 2, 43.2, s, family=SANS, fontsize=7.8, color=INK, ha="center", va="center")
        if i < 2:
            ax.add_patch(FancyArrowPatch((x + sw + 0.3, 43.2), (sx[i + 1] - 0.3, 43.2),
                         arrowstyle="-|>", mutation_scale=10, color=ACCENT, lw=1.6, zorder=5))

    # KAM cards
    cards = [("Ignacio Morales", "Key Account Manager", "BHP  &  Codelco", "Escondida · Andina · Los Pelambres · Collahuasi · El Teniente"),
             ("Mario Oestreicher", "Key Account Manager", "Private mining companies", "Caserones (Fase 3 flotation) and the wider private field")]
    cx = [L, 50.5]
    for x0, (name, role, accts, note) in zip(cx, cards):
        _node(ax, x0, 16, 44, 19, PAPER, edge=SLATE_LT, lw=1.0)
        ax.text(x0 + 2.2, 31.0, name, family=SERIF, fontsize=12.5, color=INK, fontweight="bold", va="center")
        ax.text(x0 + 2.2, 27.6, role, family=SANS, fontsize=7.6, color=MUTED, fontweight="bold", va="center")
        ax.text(x0 + 2.2, 23.4, accts, family=SERIF, fontsize=11.5, color=SLATE, fontweight="bold", va="center")
        ax.text(x0 + 2.2, 19.4, note, family=SANS, fontsize=7.6, color=SECOND, style="italic", va="center")

    _takebar(fig, ax, L, R, "THE PARTNERSHIP",
             [("Sales owns the relationship", "we make them fluent in what we solve"),
              ("Two KAMs cover the market", "Morales (majors), Oestreicher (private)"),
              ("Bring them in early", "armed with the value-capture page")])
    _foot(fig, "Advanced Analytics — Honeywell Chile · internal working view")
    return fig


# =============================================================================
#  Value-capture calculator (worked, illustrative)
# =============================================================================
def v6_value():
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "Go-to-market · the instrument",
          "One calculator turns a ~1–2% throughput gain into a customer's dollars and our margin",
          exhibit="Exhibit 9")

    # left: inputs + the chain
    ax.text(L, 71.5, "THE TEMPLATE — POPULATED PER SITE WITH THE CUSTOMER'S REAL NUMBERS",
            family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")
    chain = [
        ("Line throughput", "≈ 100,000 t/day", "illustrative"),
        ("× uplift", "+1.5%  =  +1,500 t/day", "the Adaptive gain"),
        ("× grade × recovery", "≈ 0.7% × 88%  =  ~9.2 t Cu/day", "site metallurgy"),
        ("× operating days", "≈ 340 days  =  ~3,150 t Cu/yr", "extra copper"),
        ("× copper price", "≈ \\$4.0/lb  =  ~\\$28M / yr", "value created"),
    ]
    yy = 65.5
    for lab, val, note in chain:
        ax.text(L, yy, lab, family=SANS, fontsize=7.8, color=SECOND, va="center")
        ax.text(L + 22, yy, val, family=SERIF, fontsize=9.5, color=INK, fontweight="bold", va="center")
        ax.plot([L, 48], [yy - 2.6, yy - 2.6], color=HAIR, lw=0.6)
        yy -= 5.4

    ax.text(L, 35.5, "WHY IT CARRIES THE ROOM", family=SANS, fontsize=7.4, color=MUTED, fontweight="bold", va="center")
    ax.text(L, 31.6, "Even at half these assumptions the annual value still", family=SANS, fontsize=7.8, color=SECOND, va="center")
    ax.text(L, 28.8, "dwarfs the ~\\$110k build — payback stays in days.", family=SERIF, fontsize=9.5, color=INK, va="center")

    # divider
    ax.plot([50, 50], [22, 68], color=HAIR, lw=0.8)

    # right: two outputs + payback
    RX = 53
    ax.text(RX, 71.5, "TWO AUDIENCES, ONE PAGE", family=SANS, fontsize=8, color=ACCENT, fontweight="bold", va="center")
    _node(ax, RX, 55, R - RX, 11, PAPER, edge=SLATE_LT, lw=1.0)
    ax.text(RX + 2, 63.2, "FOR THE CUSTOMER", family=SANS, fontsize=7.4, color=SLATE, fontweight="bold", va="center")
    ax.text(RX + 2, 59.4, "~\\$28M / yr of extra copper vs a ~\\$110k project", family=SERIF, fontsize=10.5, color=INK, va="center")
    ax.text(RX + 2, 56.4, "— payback measured in days; a number a plant manager defends upward.", family=SANS, fontsize=7.2, color=SECOND, style="italic", va="center")
    _node(ax, RX, 41.5, R - RX, 11, SLATE_FACE, edge=SLATE_LT, lw=1.0)
    ax.text(RX + 2, 49.7, "FOR US", family=SANS, fontsize=7.4, color=SLATE, fontweight="bold", va="center")
    ax.text(RX + 2, 45.9, "Margin, pipeline and a price we can hold —", family=SERIF, fontsize=10.5, color=INK, va="center")
    ax.text(RX + 2, 42.9, "the same page defends value instead of discounting it.", family=SANS, fontsize=7.2, color=SECOND, style="italic", va="center")

    # north star chips
    ax.text(RX, 37.5, "NORTH STAR", family=SANS, fontsize=7.4, color=MUTED, fontweight="bold", va="center")
    chips = ["Margin", "Pipeline", "Headcount", "Efficiency"]
    gap = 2.0
    cw = ((R - RX) - gap * (len(chips) - 1)) / len(chips)
    for k, ch in enumerate(chips):
        x0 = RX + k * (cw + gap)
        _chip(ax, x0, 30.5, cw, 5.0, ch, fs=7.8)

    _takebar(fig, ax, L, R, "ONE PAGE, TWO LANGUAGES",
             [("Two audiences, one page", "customer dollars and our own margin"),
              ("Value dwarfs cost", "~\\$28M/yr illustrative vs a ~\\$110k build"),
              ("Built once, reused everywhere", "assessments, workshops, proposals")])
    _foot(fig, "Illustrative worked example — figures are placeholders, populated per site with the customer's real data. Not a claim.")
    return fig


# =============================================================================
#  Frontier bet 1 — GenAI / agentic
# =============================================================================
def v6_genai():
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "Frontier bets · agentic",
          "Agentic tools can compress control-room response — a bounded, measurable extension of the engine",
          exhibit="Exhibit 10")

    ax.text(L, 71.5, "THREE USE CASES, IN THE CONTROL ROOM", family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")
    cases = [
        ("Control-room copilot", ["Surface likely causes and next", "actions during an upset —", "reduce mean-time-to-resolve."],
         "measurable: MTTR", "e.g. ranks likely causes on a trip"),
        ("Plant-status digest", ["Auto-summarise plant state for", "shift handover and morning", "meetings."],
         "measurable: time saved", "e.g. a one-paragraph shift summary"),
        ("Lightweight forecasts", ["Short-horizon predictions for", "throughput and quality to aid", "planning."],
         "measurable: hit-rate", "e.g. a next-8-hour throughput band"),
    ]
    cx = [L, 35.2, 65.5]
    cw = 29
    for x0, (name, lines, metric, eg) in zip(cx, cases):
        _node(ax, x0, 42, cw, 30, PAPER, edge=HAIR, lw=0.9)
        ax.text(x0 + 2.0, 68.5, name, family=SERIF, fontsize=10.5, color=INK, fontweight="bold", va="center")
        for j, ln in enumerate(lines):
            ax.text(x0 + 2.0, 64.4 - j * 2.8, ln, family=SANS, fontsize=7.5, color=SECOND, va="center")
        ax.text(x0 + 2.0, 51.6, eg, family=SANS, fontsize=7.0, color=MUTED, style="italic", va="center")
        ax.plot([x0 + 2.0, x0 + 5.4], [48.0, 48.0], color=ACCENT, lw=1.8, solid_capstyle="butt")
        ax.text(x0 + 2.0, 45.4, metric, family=SANS, fontsize=7.4, color=ACCENT, fontweight="bold", va="center")

    # how it fits
    ax.text(L, 37.5, "HOW IT FITS — LEVERAGE WHAT ALREADY EXISTS", family=SANS, fontsize=8, color=SLATE, fontweight="bold", va="center")
    fits = [("Our edge", "OT data access + process domain the dev team lacks on its own"),
            ("The dev team", "a separate group already building LLM tools / PoCs — matrix-link it to us"),
            ("The platform", "corporate Experion Cognition, plus what we build locally in Chile")]
    yy = 33.0
    for lab, txt in fits:
        ax.text(L, yy, lab, family=SANS, fontsize=7.8, color=INK, fontweight="bold", va="center")
        ax.text(L + 16, yy, txt, family=SANS, fontsize=7.8, color=SECOND, va="center")
        yy -= 4.2
    ax.plot([L, R], [21.5, 21.5], color=HAIR, lw=0.7)
    ax.text(L, 19.0, "GUARDRAILS", family=SANS, fontsize=7.6, color=MUTED, fontweight="bold", va="center")
    ax.text(L + 16, 19.0, "bounded scope  ·  human-in-the-loop  ·  interpretable outputs  ·  measured against a baseline before it scales",
            family=SANS, fontsize=7.6, color=SECOND, va="center")

    _takebar(fig, ax, L, R, "FIRST STEP",
             [("A bounded extension", "control-room MTTR, status, forecasts"),
              ("Leverage what exists", "our OT access + the dev team + Experion Cognition"),
              ("Prove it, then scale", "one PoC, measured, interpretable")])
    _foot(fig, "Advanced Analytics — Honeywell Chile · exploratory; use cases and metrics to be validated with the control room")
    return fig


# =============================================================================
#  Frontier bet 2 — Smart APC Supervisor / Corporate Development Center
# =============================================================================
def v6_smartapc():
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "Frontier bets · corporate",
          "Reconnecting with the Corporate Development Center is a chance to feed our field lessons into Smart APC",
          exhibit="Exhibit 11")

    # two approaches (honest, not villainizing)
    ax.text(L, 71.5, "TWO APPROACHES — COMPLEMENTARY, NOT COMPETING", family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")
    _node(ax, L, 47, 44, 22, PAPER, edge=SLATE_LT, lw=1.0)
    ax.text(L + 2.2, 65.5, "Adaptive (Chile)", family=SERIF, fontsize=11, color=INK, fontweight="bold", va="center")
    for j, ln in enumerate(["Maps a specific, explainable process relation", "(e.g. SAG power/pressure) and picks the range.", "Interpretable · OT/URT-deployed · trust-first."]):
        ax.text(L + 2.2, 61.5 - j * 3.2, ln, family=SANS, fontsize=7.5, color=SECOND, va="center")
    _node(ax, 52, 47, 44, 22, PAPER, edge=HAIR, lw=0.9)
    ax.text(54.2, 65.5, "Smart APC Supervisor (corporate)", family=SERIF, fontsize=11, color=INK, fontweight="bold", va="center")
    for j, ln in enumerate(["ML feeding a Differential-Evolution optimiser", "across many variables — broad and powerful,", "but more black-box, harder to trust on-plant."]):
        ax.text(54.2, 61.5 - j * 3.2, ln, family=SANS, fontsize=7.5, color=SECOND, va="center")
    ax.text(L, 43.0, "Mining is failure-intolerant — interpretability is what earns the right to automate a plant.",
            family=SERIF, fontsize=9.5, color=INK, style="italic", va="center")

    # the opportunity
    ax.plot([L, R], [39.0, 39.0], color=HAIR, lw=0.8)
    ax.text(L, 35.5, "THE OPPORTUNITY — EXPLORE & COLLABORATE", family=SANS, fontsize=8, color=ACCENT, fontweight="bold", va="center")
    opp = [("Reconnect", "re-open the channel with the Corporate Development Center"),
           ("Contribute", "feed field lessons — interpretability, OT/URT deployment, commissioning — into their roadmap"),
           ("Share plumbing", "the URT kit and value-capture page are product-agnostic; they could serve both")]
    yy = 31.0
    for lab, txt in opp:
        ax.text(L, yy, lab, family=SANS, fontsize=7.8, color=INK, fontweight="bold", va="center")
        ax.text(L + 15, yy, txt, family=SANS, fontsize=7.8, color=SECOND, va="center")
        yy -= 4.2

    _takebar(fig, ax, L, R, "POSTURE",
             [("Collaborate, not compete", "reconnect with the Corporate Dev Center"),
              ("Interpretability is our edge", "trust is what installs on a critical plant"),
              ("Shared plumbing helps both", "URT kit + value-capture are product-agnostic")])
    _foot(fig, "Advanced Analytics — Honeywell Chile · exploratory; no positioning against an existing corporate product implied")
    return fig


# =============================================================================
#  Competitive positioning
# =============================================================================
def v6_positioning():
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "Positioning",
          "We win on trust and proximity — interpretable, OT-deployed, and attached to plants we already run",
          exhibit="Exhibit 12")

    cols = [("THE ALTERNATIVE", L), ("ITS LIMIT ON A MINING PLANT", 34), ("OUR EDGE", 66)]
    for name, x in cols:
        ax.text(x, 71.5, name, family=SANS, fontsize=7.0, color=ACCENT, fontweight="bold", va="center")
    ax.plot([L, R], [69.5, 69.5], color=INK, lw=0.9)
    rows = [
        ("Cloud analytics vendors", "no control integration; data leaves the OT network",
         "we embed the model in the controller, via URT"),
        ("In-house builds (majors)", "only ~2–3 operators can staff it; slow to stand up",
         "a proven Adaptive product, deployable now"),
        ("Black-box optimisers", "hard to trust where failure is not tolerated",
         "interpretable — operators see what it does & why"),
        ("Generic APC alone", "static; leaves the last 1–2% of throughput on the table",
         "the Adaptive layer captures that margin"),
    ]
    yy = 64.5
    for alt, limit, edge in rows:
        ax.text(L, yy, alt, family=SERIF, fontsize=10, color=INK, fontweight="bold", va="center")
        ax.text(34, yy, limit, family=SANS, fontsize=7.8, color=SECOND, va="center")
        ax.add_patch(Rectangle((66, yy - 0.3), 1.0, 0.5, facecolor=ACCENT, edgecolor="none", zorder=3))
        ax.text(68, yy, edge, family=SANS, fontsize=7.8, color=INK, va="center")
        ax.plot([L, R], [yy - 4.2, yy - 4.2], color=HAIR, lw=0.6)
        yy -= 8.3

    # four pillars of the edge
    ax.text(L, 29.5, "THE FOUR THINGS THAT ARE HARD TO COPY", family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")
    pillars = ["Interpretability", "OT / URT deployment", "Installed control base", "Chile reference density"]
    gap = 2.5
    cw = ((R - L) - gap * (len(pillars) - 1)) / len(pillars)
    for k, p in enumerate(pillars):
        x0 = L + k * (cw + gap)
        _chip(ax, x0, 22.5, cw, 5.5, p, face=SLATE_FACE, tcol=SLATE, fs=8.2)

    _takebar(fig, ax, L, R, "THE POSITION",
             [("Trust and proximity win", "not raw algorithm horsepower"),
              ("Hard to copy", "interpretable, OT-deployed, on plants we run"),
              ("Reference density compounds", "the Chile cluster is the moat")])
    _foot(fig, "Advanced Analytics — Honeywell Chile · positioning is this team's assessment, consistent with the market briefing")
    return fig


# =============================================================================
#  Funding & accountability — the one-page tracker (no owners)
# =============================================================================
def v6_tracker():
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "Execution · funding",
          "Funded inside installs already sold and governed by a one-page tracker — no new budget on day one",
          exhibit="Exhibit 13")

    ax.text(L, 71.5, "THE ONE-PAGE TRACKER — REVIEWED MONTHLY WITH STJPE & PABLO", family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")
    cols = [("WORKSTREAM ITEM", L), ("BILLED TO", 46), ("EXPECTED EFFECT", 66), ("STATUS", 86)]
    for name, x in cols:
        ax.text(x, 67.5, name, family=SANS, fontsize=7.0, color=ACCENT, fontweight="bold", va="center")
    ax.plot([L, R], [65.7, 65.7], color=INK, lw=0.9)
    rows = [
        ("Extract Adaptive SAG core v1", "Andina install", "Time-to-deploy", "In progress"),
        ("Value-capture calculator", "Assessment support", "Pipeline · margin", "Scoping"),
        ("URT / OT integration kit v1", "Los Colorados", "Efficiency", "In progress"),
        ("'Lite' entry offer, defined", "Flotation follow-on", "Pipeline", "Next"),
        ("One agentic PoC (MTTR)", "TBD workshop lead", "New workstream", "Exploratory"),
    ]
    yy = 62.0
    for item, billed, effect, status in rows:
        ax.text(L, yy, item, family=SANS, fontsize=8.2, color=INK, fontweight="bold", va="center")
        ax.text(46, yy, billed, family=SANS, fontsize=7.8, color=SECOND, va="center")
        ax.text(66, yy, effect, family=SANS, fontsize=7.8, color=SLATE, fontweight="bold", va="center")
        ax.text(86, yy, status, family=SANS, fontsize=7.8, color=SECOND, style="italic", va="center")
        ax.plot([L, R], [yy - 3.0, yy - 3.0], color=HAIR, lw=0.6)
        yy -= 6.0

    # the funding logic
    ax.text(L, 29.5, "THE FUNDING LOGIC", family=SANS, fontsize=8, color=SLATE, fontweight="bold", va="center")
    logic = ["No separate R&D budget — each item is an accounted deliverable inside a live, funded install.",
             "The monthly review is the funding decision, the roadmap check-in, and the early-warning system in one object.",
             "Good intentions become responsibilities — with a line, a bill code, and an expected effect."]
    yy = 25.5
    for l in logic:
        ax.add_patch(Rectangle((L, yy - 0.3), 1.0, 0.5, facecolor=ACCENT, edgecolor="none", zorder=3))
        ax.text(L + 2.2, yy, l, family=SANS, fontsize=8.0, color=SECOND, va="center")
        yy -= 4.0

    _takebar(fig, ax, L, R, "THE MECHANISM",
             [("Funded by projects", "each item bills to a live install"),
              ("One page, once a month", "funding call + roadmap + early warning"),
              ("No budget asked on day one", "earned by evidence on the tracker")])
    _foot(fig, "Advanced Analytics — Honeywell Chile · illustrative tracker rows")
    return fig


# =============================================================================
#  Roadmap — workstreams × horizons
# =============================================================================
def v6_roadmap():
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "Execution · roadmap",
          "What advances each dimension, horizon by horizon — and the value each stage returns",
          exhibit="Exhibit 14")

    xcol = [30, 52.5, 75]                      # start-x of each horizon column
    tints = [SLATE, "#6d8894", INK_DK]
    heads = ["0–6 MONTHS", "6–18 MONTHS", "18–36 MONTHS"]
    ax.text(L, 72.2, "DIMENSION", family=SANS, fontsize=7.0, color=MUTED, fontweight="bold", va="center")
    for x, h, t in zip(xcol, heads, tints):
        ax.text(x, 72.2, h, family=SANS, fontsize=8, color=t, fontweight="bold", va="center")
        ax.plot([x, x + 15], [70.4, 70.4], color=t, lw=2.2, solid_capstyle="butt")
    ax.plot([L, R], [69.2, 69.2], color=INK, lw=0.9)

    rows = [
        ("Portfolio &\nproductize",
         ["Extract Adaptive SAG core v1 from", "Andina (tracked); write the 'Lite' spec"],
         ["Reuse the core at Los Colorados; hit", "~3-mo delivery; productise Flotation"],
         ["SAG · Flotation · Gains packaged", "with kits + a release cadence"]),
        ("Operating\nmodel",
         ["Name Build vs Deploy; protect Build", "time; brief the mixed-team model"],
         ["One install led by an implementer;", "formalise the implementer pool + kit"],
         ["Area staffs Deploy from spare", "capacity; the core five focus on Build"]),
        ("Go-to-\nmarket",
         ["Ship the value-capture page into the", "next assessment; brief the two KAMs"],
         ["Land 1–2 'Lite' entries, expand one;", "build a reusable workshop demo kit"],
         ["A repeatable land-and-expand motion", "across Chile / LatAm accounts"]),
        ("Frontier",
         ["Scope one agentic PoC (MTTR); map the", "dev-team link; contact Corporate Dev"],
         ["Deliver the PoC, measure MTTR; open", "a first Smart APC collaboration item"],
         ["Agentic as a standing product line;", "sustained Smart APC contribution"]),
        ("Funding &\ncadence",
         ["Stand up the one-page tracker; start", "the monthly review with Stjpe & Pablo"],
         ["Show core-extraction ROI; earn a", "small protected Build allocation"],
         ["Self-sustaining engine; budget", "earned by evidence, not asked upfront"]),
    ]
    anchors = [64.0, 56.4, 48.8, 41.2, 33.6]
    for (ws, c0, c1, c2), ya in zip(rows, anchors):
        for k, wl in enumerate(ws.split("\n")):
            ax.text(L, ya + 1.4 - k * 2.7, wl, family=SERIF, fontsize=9.3, color=INK, fontweight="bold", va="center")
        for x, cell in zip(xcol, [c0, c1, c2]):
            for j, ln in enumerate(cell):
                ax.text(x, ya + 1.4 - j * 2.7, ln, family=SANS, fontsize=7.1, color=SECOND, va="center")
        ax.plot([L, R], [ya - 3.6, ya - 3.6], color=HAIR, lw=0.6)

    # expected-value payoff band
    _node(ax, L - 0.3, 4.0, (R - L) + 0.6, 22.0, SLATE_FACE, edge=SLATE_LT, lw=0.9)
    ax.plot([L + 1.3, L + 1.3], [5.4, 24.6], color=ACCENT, lw=2.6, solid_capstyle="butt", zorder=4)
    ax.text(L + 3.2, 22.0, "KEY", family=SANS, fontsize=8, color=ACCENT, fontweight="bold", va="center")
    ax.text(L + 3.2, 18.8, "TAKEAWAYS", family=SANS, fontsize=8, color=ACCENT, fontweight="bold", va="center")
    ax.text(L + 3.2, 15.0, "the value each", family=SANS, fontsize=6.8, color=MUTED, style="italic", va="center")
    ax.text(L + 3.2, 12.6, "stage returns", family=SANS, fontsize=6.8, color=MUTED, style="italic", va="center")
    vals = [
        ("Foundation laid", ["Core v1 + calculator + tracker + URT kit", "exist — funded inside installs, ~no extra cost"]),
        ("~40% leaner per install", ["+1–2 'Lite' wins, one expanded to full scope;", "same team, more throughput — Margin & pipeline up"]),
        ("A product factory", ["Invent here, deploy across the area;", "growth decoupled from headcount"]),
    ]
    for x, (big, subs) in zip(xcol, vals):
        ax.text(x, 21.0, big, family=SERIF, fontsize=11, color=ACCENT, fontweight="bold", va="center")
        for j, s in enumerate(subs):
            ax.text(x, 16.6 - j * 2.9, s, family=SANS, fontsize=7.2, color=INK if j == 0 else SECOND, va="center")

    _foot(fig, "Advanced Analytics — Honeywell Chile · a working plan to check against; value is directional, not a forecast")
    return fig


# =============================================================================
#  The ask
# =============================================================================
def v6_ask():
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "The ask",
          "What we're asking: align on the plan, adopt the tracker, meet monthly, and clear two roadblocks",
          exhibit="Exhibit 16")

    asks = [
        ("01", "Align on the six moves", "Agree with the plan-on-a-page — or push back. That disagreement is the most valuable thing we can have early."),
        ("02", "Adopt the shared instrument", "Take the roadmap and the one-page tracker as ours — the object we review together each month."),
        ("03", "Meet monthly, clear the path", "A standing check-in so drift and roadblocks surface early, while they're still cheap to fix."),
    ]
    tops = [66, 54, 42]
    for (num, title, body), top in zip(asks, tops):
        ax.text(8, top - 2.4, num, family=SERIF, fontsize=24, color=SLATE_LT, fontweight="bold", ha="center", va="center")
        ax.text(15, top - 0.8, title, family=SERIF, fontsize=12.5, color=INK, fontweight="bold", va="center")
        ax.text(15, top - 4.6, body, family=SANS, fontsize=8.2, color=SECOND, va="center")
        if top != tops[-1]:
            ax.plot([15, R], [top - 7.6, top - 7.6], color=HAIR, lw=0.6)

    # two roadblocks
    _node(ax, L, 22, (R - L), 12.5, SLATE_FACE, edge=SLATE_LT, lw=0.9)
    ax.text(L + 2.4, 31.5, "THE TWO THINGS ONLY YOU CAN CLEAR", family=SANS, fontsize=8, color=SLATE, fontweight="bold", va="center")
    ax.text(L + 2.4, 27.8, "(a)  Let encapsulation be an accounted deliverable inside live projects.", family=SERIF, fontsize=10, color=INK, va="center")
    ax.text(L + 2.4, 24.4, "(b)  Open access to spare area capacity as implementers when we scale.", family=SERIF, fontsize=10, color=INK, va="center")
    ax.text(R - 1.5, 19.5, "NORTH STAR   Margin · Project pipeline · Headcount optimisation · Efficiency",
            family=SANS, fontsize=7.2, color=MUTED, fontweight="bold", va="center", ha="right")

    _takebar(fig, ax, L, R, "AND FOR LATER",
             [("Align on the plan", "agree or push back on the six moves"),
              ("Adopt the tracker, meet monthly", "our shared instrument"),
              ("Clear two roadblocks", "accounted build-time; access to implementers")],
             accent=ACCENT, face=RED_FACE, edge=RED_EDGE)
    _foot(fig, "Advanced Analytics — Honeywell Chile · internal working view, July 2026")
    return fig


# =============================================================================
#  Execution playbook — the auto-contained operating matrix
# =============================================================================
def v6_execution_matrix():
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "Execution · playbook",
          ["How each dimension advances — the next step, who owns it, the cadence,",
           "the main risk, and the enabler that de-risks it"],
          exhibit="Exhibit 15")

    # operating-cadence band (the check-in rhythm, once, up top)
    _node(ax, L - 0.3, 68.5, (R - L) + 0.6, 6.2, SLATE_FACE, edge=SLATE_LT, lw=0.9)
    ax.plot([L + 1.2, L + 1.2], [69.6, 73.6], color=ACCENT, lw=2.4, solid_capstyle="butt", zorder=4)
    ax.text(L + 2.8, 72.6, "OPERATING CADENCE", family=SANS, fontsize=7.6, color=ACCENT, fontweight="bold", va="center")
    ax.text(L + 2.8, 70.0, "Monthly plan review with Stjpe & Pablo  ·  quarterly value check  ·  PoC / stage-gate reviews as they fall due",
            family=SERIF, fontsize=9.4, color=INK, va="center")

    # column layout
    cols = [("DIMENSION", L), ("NEXT CONCRETE STEP", 19), ("KEY STAKEHOLDERS", 42),
            ("CADENCE", 59), ("MAIN RISK", 71), ("MAIN ENABLER", 83)]
    for name, x in cols:
        ax.text(x, 64.5, name, family=SANS, fontsize=6.8, color=ACCENT, fontweight="bold", va="center")
    ax.plot([L, R], [62.8, 62.8], color=INK, lw=0.9)
    xs = [x for _, x in cols]

    rows = [
        ("Portfolio &\nproductize",
         ["Extract SAG core v1 in Andina;", "write the 'Lite' spec"],
         ["Build team, process eng,", "site teams"],
         ["Biweekly core-", "extraction sync"],
         ["Slips under", "delivery pressure"],
         ["Live installs", "fund the work"]),
        ("Operating\nmodel",
         ["Name Build vs Deploy;", "protect Build time"],
         ["Stjpe; APC / Simulation /", "Process leads"],
         ["Monthly capacity", "review"],
         ["Read as offloading", "delivery to the area"],
         ["Yesenia proof +", "spare capacity"]),
        ("Go-to-\nmarket",
         ["Ship value-capture page;", "embed in next assessment"],
         ["Sales — Morales, Oestreicher;", "Pablo"],
         ["Per assessment /", "per workshop"],
         ["Value left", "unquantified"],
         ["Engines already", "running"]),
        ("Frontier",
         ["Scope one agentic PoC (MTTR);", "contact Corporate Dev"],
         ["Dev team; control-room", "users; Corp Dev Center"],
         ["PoC gate at", "6–8 weeks"],
         ["Hype / scope", "creep; no owner"],
         ["Our OT + process", "domain access"]),
        ("Funding &\ncadence",
         ["Stand up the tracker;", "start the monthly review"],
         ["Stjpe, Pablo", ""],
         ["Monthly; quarterly", "value check"],
         ["Nowhere to charge", "non-billable work"],
         ["Tracker ties items", "to funded installs"]),
    ]
    anchors = [57.0, 48.4, 39.8, 31.2, 22.6]
    for row, ya in zip(rows, anchors):
        ws = row[0]
        for k, wl in enumerate(ws.split("\n")):
            ax.text(L, ya + 1.3 - k * 2.6, wl, family=SERIF, fontsize=9.0, color=INK, fontweight="bold", va="center")
        for x, cell in zip(xs[1:], row[1:]):
            for j, ln in enumerate(cell):
                col = ACCENT if (x == 71 and j == 0) else SECOND     # tint the risk headline
                ax.text(x, ya + 1.3 - j * 2.6, ln, family=SANS, fontsize=6.9, color=col, va="center")
        ax.plot([L, R], [ya - 4.0, ya - 4.0], color=HAIR, lw=0.6)

    _takebar(fig, ax, L, R, "HOW WE RUN IT",
             [("Every dimension has an owner", "next step, stakeholders, cadence"),
              ("Risks named up front", "and the enabler that de-risks each"),
              ("One monthly rhythm", "plan review + quarterly value check")])
    _foot(fig, "Advanced Analytics — Honeywell Chile · stakeholders and cadence are proposed; risks/enablers are this team's read")
    return fig
