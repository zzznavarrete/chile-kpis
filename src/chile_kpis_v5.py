"""Chile KPIs — v5 chapter builders ("From Insight to Action").

Deck-only, wide (16:9) editorial exhibits for the go-to-market + operating-model
chapter on the Advanced Analytics team (Honeywell Chile). They reuse the design
system defined in chile_kpis_helpers (palette, fonts, masthead), so the chapter
reads as one deck with the market briefing that precedes it.

Every builder returns a matplotlib Figure at (12.8, 6.55) — the same canvas the
other deck exhibits use — and hard-codes its copy near the top of the function so
the text is easy to find and edit.
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, FancyBboxPatch, Circle, FancyArrowPatch

from chile_kpis_helpers import (
    INK, SECOND, MUTED, HAIR, PAPER, ACCENT, SLATE, SLATE_LT, SERIF, SANS,
    _masthead, _ink_on,
)

FW, FH = 12.8, 6.55
RED_FACE, RED_EDGE = "#f7ecec", "#e6c9c9"
SLATE_FACE = "#eef0f0"


# ---- shared primitives ------------------------------------------------------
def _wide():
    fig = plt.figure(figsize=(FW, FH))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
    return fig, ax


def _node(ax, x0, y0, w, h, face, edge=HAIR, lw=0.8):
    ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0,rounding_size=1.4",
                 facecolor=face, edgecolor=edge, lw=lw, zorder=3, mutation_aspect=0.6))


def _strip(ax, L, R, label, head, support, accent=SLATE, face=SLATE_FACE, edge=SLATE_LT):
    """The closing band every exhibit ends on (y 3..16)."""
    _node(ax, L - 0.3, 3.0, (R - L) + 0.6, 13.0, face, edge=edge, lw=0.9)
    ax.plot([L + 1.4, L + 1.4], [4.6, 14.4], color=accent, lw=2.4, solid_capstyle="butt", zorder=4)
    ax.text(L + 3.2, 13.5, label, family=SANS, fontsize=8, color=accent, fontweight="bold", va="center")
    ax.text(L + 3.2, 10.4, head, family=SERIF, fontsize=10.5, color=INK, va="center")
    for j, line in enumerate(support):
        ax.text(L + 3.2, 7.5 - j * 2.5, line, family=SANS, fontsize=7.8, color=SECOND, style="italic", va="center")


def _foot(fig, text="Advanced Analytics — Honeywell Chile · internal working view, July 2026"):
    fig.text(0.965, 0.008, text, family=SANS, fontsize=6.8, color=MUTED, ha="right")


def _arrow(ax, x0, y0, x1, y1, color=MUTED, lw=1.4):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=12,
                 color=color, lw=lw, zorder=4, shrinkA=0, shrinkB=0))


# =============================================================================
#  1 · The one-page view — the vision to align on
# =============================================================================
def v5_onepager():
    fig, ax = _wide(); L, R = 4.5, 95.5
    _masthead(fig, "THE PLAN · ONE-PAGE VIEW", "A proven pilot, ready to become a product",
              "Turning the market view into an operating plan for the group", x0=0.035, hl_in=0.64)

    ax.text(L, 83.4, "This chapter turns the briefing inward: given the opportunity, how this group captures it —",
            family=SERIF, fontsize=10.5, color=SECOND, va="center")
    ax.text(L, 80.0, "with what already works, the people already here, and the channels already running.",
            family=SERIF, fontsize=10.5, color=SECOND, va="center")
    ax.plot([L, R], [74.5, 74.5], color=HAIR, lw=0.8)

    blocks = [
        ("WHERE WE STAND",
         "Adaptive SAG APC reliably lifts throughput ~1–2% above APC, and is spreading across BHP and Codelco.",
         "Demand appears not to be the constraint — our capacity to deliver is."),
        ("THE MOVE",
         "Encapsulate what already works, so it deploys faster and by more hands than only ours.",
         "From a delivery crew to a team that both builds repeatable products and deploys them."),
        ("THE UNLOCK",
         "Plug into the channels already in motion — assessments, division workshops, the sales team.",
         "We arm demand that already exists rather than trying to invent it."),
    ]
    ytop = [68, 52, 36]
    for (label, line, sub), yb in zip(blocks, ytop):
        ax.plot([L, L], [yb - 6.5, yb + 2.0], color=SLATE_LT, lw=2.4, solid_capstyle="butt")
        ax.text(L + 2.4, yb + 0.6, label, family=SANS, fontsize=8, color=ACCENT, fontweight="bold", va="center")
        ax.text(L + 2.4, yb - 3.0, line, family=SERIF, fontsize=12.5, color=INK, va="center")
        ax.text(L + 2.4, yb - 6.2, sub, family=SANS, fontsize=8.2, color=SECOND, style="italic", va="center")

    _strip(ax, L, R, "THE VISION",
           "A proven product, currently trapped inside a project-delivery model — and the deliberate steps to free it.",
           ["If we align on this one paragraph, everything that follows is just the how."])
    _foot(fig)
    return fig


# =============================================================================
#  2 · What we've already proven — portfolio + account map
# =============================================================================
def v5_portfolio():
    fig, ax = _wide(); L, R = 4.5, 95.5
    _masthead(fig, "THE PLAN · WHAT WE'VE PROVEN", "The evidence, on the ground",
              "Three project-products, one spreading fast across the majors", x0=0.035, hl_in=0.62)

    # --- left: portfolio maturity ladder ---
    ax.text(L, 86.5, "PORTFOLIO MATURITY", family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")
    TX0, TX1 = L, 44.0                      # maturity track extent
    ax.plot([TX0, TX1], [30.5, 30.5], color=HAIR, lw=1.0)
    for xx, lab in [(TX0, "EARLY"), ((TX0 + TX1) / 2, "EMERGING"), (TX1, "PROVEN")]:
        ax.plot([xx, xx], [30.0, 31.0], color=MUTED, lw=0.8)
        ax.text(xx, 27.8, lab, family=SANS, fontsize=6.6, color=MUTED, fontweight="bold", ha="center", va="center")

    def xat(frac):
        return TX0 + (TX1 - TX0) * frac

    products = [
        ("Adaptive SAG APC", "the flagship — ~1–2% throughput above APC", 1.00, ACCENT, 78),
        ("Adaptive Flotation APC", "a 'Lite' scope shipped in 5.5 wks vs ~5 mo", 0.45, SLATE, 62),
        ("Adaptive Gains", "autonomous gain adaptation — early", 0.16, SLATE_LT, 46),
    ]
    for name, byline, frac, col, yb in products:
        ax.plot([TX0, xat(frac)], [yb, yb], color=col, lw=3.4, solid_capstyle="round", zorder=3)
        ax.add_patch(Circle((xat(frac), yb), 0.85, facecolor=col, edgecolor=PAPER, lw=1.2, zorder=4))
        ax.text(TX0, yb + 3.4, name, family=SERIF, fontsize=11, color=INK, fontweight="bold", va="center")
        ax.text(TX0, yb - 3.0, byline, family=SANS, fontsize=7.6, color=SECOND, style="italic", va="center")

    # divider
    ax.plot([49, 49], [24, 88], color=HAIR, lw=0.8)

    # --- right: Chile account map (funnel of stages) ---
    RX = 52.5
    ax.text(RX, 86.5, "THE CHILE ACCOUNT MAP", family=SANS, fontsize=8, color=ACCENT, fontweight="bold", va="center")
    stages = [
        ("DEPLOYED & IMPROVING", "Escondida — Laguna Seca (now Support & C.I.), Los Colorados SAG1 + SAG2", SLATE, "#ffffff"),
        ("LANDING", "Codelco Andina — first deployment", "#6d8894", "#ffffff"),
        ("PILOT", "Los Pelambres", SLATE_LT, INK),
        ("PROPOSAL", "Collahuasi", "#c3d0d5", INK),
        ("EVALUATION", "El Teniente", "#dfe6e8", INK),
    ]
    yb = 78.5
    for i, (stage, who, col, tc) in enumerate(stages):
        w = 43.0 - i * 3.4                  # gently narrowing = a funnel
        ax.add_patch(FancyBboxPatch((RX, yb - 6.4), w, 6.0, boxstyle="round,pad=0,rounding_size=0.8",
                     facecolor=col, edgecolor="none", zorder=3))
        ax.text(RX + 1.6, yb - 1.9, stage, family=SANS, fontsize=7.4, color=tc, fontweight="bold", va="center")
        ax.text(RX + 1.6, yb - 4.4, who, family=SANS, fontsize=7.6, color=tc, va="center")
        yb -= 8.5

    _strip(ax, L, R, "THE READ",
           "Momentum is real and spans both majors — the binding constraint is our capacity to deliver, not demand.",
           ["A pilot proven at one plant makes the neighbours viable — the cluster does the selling."])
    _foot(fig)
    return fig


# =============================================================================
#  3 · Product, not project — where the 5 months go + how we fund the fix
# =============================================================================
def v5_productization():
    fig, ax = _wide(); L, R = 4.5, 95.5
    _masthead(fig, "THE PLAN · PRODUCT, NOT PROJECT", "From bespoke to repeatable",
              "Most of a five-month install is spent re-deriving what should be built once", x0=0.035, hl_in=0.62)

    # --- left: where the effort goes (two bars, length ∝ months) ---
    ax.text(L, 86.5, "WHERE A FIVE-MONTH INSTALL GOES", family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")
    BX = L
    unit = (54.0 - L) / 5.0                 # horizontal units per month

    def bar(yb, months, segs, tag):
        x = BX
        for frac, col, txt, tc in segs:
            w = months * unit * frac
            ax.add_patch(Rectangle((x, yb), w - 0.3, 4.6, facecolor=col, edgecolor="none", zorder=3))
            if w > 9:
                ax.text(x + 1.4, yb + 2.3, txt, family=SANS, fontsize=7.0, color=tc, fontweight="bold", va="center", zorder=5)
            x += w
        ax.text(x + 1.4, yb + 2.3, tag, family=SANS, fontsize=8.5, color=INK, fontweight="bold", va="center")

    ax.text(L, 78.5, "TODAY", family=SANS, fontsize=7, color=MUTED, fontweight="bold", va="center")
    bar(72.5, 5.0, [(0.68, SLATE_LT, "re-derived each site", INK), (0.32, SLATE, "site-specific", "#ffffff")], "~5 mo")
    ax.text(L, 63.5, "WITH A PRODUCT", family=SANS, fontsize=7, color=ACCENT, fontweight="bold", va="center")
    bar(57.5, 3.0, [(0.55, SLATE, "reusable core — built once", "#ffffff"), (0.45, SLATE_LT, "site-specific", INK)], "~3 mo")
    ax.text(L, 50.5, "The reusable core — models, the URT integration pattern, the levantamiento template and", family=SANS, fontsize=7.8, color=SECOND, style="italic", va="center")
    ax.text(L, 47.8, "commissioning playbook — is built once and amortised; only the per-site layer repeats.", family=SANS, fontsize=7.8, color=SECOND, style="italic", va="center")

    # divider
    ax.plot([60, 60], [26, 88], color=HAIR, lw=0.8)

    # --- right: the real project team (FTE %) ---
    RX = 63.5
    ax.text(RX, 86.5, "A TYPICAL PROJECT TEAM — NON-OPTIMISED", family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")
    team = [
        ("Data scientist", 100, "full project"),
        ("Process engineer", 50, "full project"),
        ("Technical lead", 30, "full project"),
        ("APC engineer", 20, "last 2 months · integration"),
    ]
    TXL = RX
    tw = (R - RX) - 8.0
    yb = 78.5
    for name, pct, note in team:
        ax.text(TXL, yb + 2.4, name, family=SANS, fontsize=8, color=INK, fontweight="bold", va="center")
        ax.text(R, yb + 2.4, f"{pct}%", family=SERIF, fontsize=11, color=INK, va="center", ha="right")
        ax.add_patch(Rectangle((TXL, yb - 1.4), tw, 2.2, facecolor="#e8eaea", edgecolor="none", zorder=2))
        ax.add_patch(Rectangle((TXL, yb - 1.4), tw * pct / 100.0, 2.2, facecolor=SLATE, edgecolor="none", zorder=3))
        ax.text(TXL, yb - 4.4, note, family=SANS, fontsize=6.9, color=MUTED, style="italic", va="center")
        yb -= 10.5

    _strip(ax, L, R, "HOW WE FUND THE FIX",
           "Extract and harden the reusable core inside the installs already funded — no separate budget.",
           ["Live now across Laguna Seca improvements, Los Colorados (SAG1+SAG2) and Andina — as a tracked deliverable."],
           accent=ACCENT, face=RED_FACE, edge=RED_EDGE)
    _foot(fig)
    return fig


# =============================================================================
#  4 · We arm the engines already running
# =============================================================================
def v5_engines():
    fig, ax = _wide(); L, R = 4.5, 95.5
    _masthead(fig, "THE PLAN · GO-TO-MARKET", "Three engines already turning",
              "We make demand that already exists convert — we don't invent it", x0=0.035, hl_in=0.62)

    engines = [
        ("ASSESSMENTS", "the paid gap-analysis", [
            "A paid study: name the gaps, then a",
            "multi-year value roadmap.",
            "",
            "We arm it with demos and ready value",
            "cases so gaps map onto our products."]),
        ("DIVISION WORKSHOPS", "full-day, division-level", [
            "Whole-division days with key people",
            "and Codelco Casa Matriz (DET, DAND).",
            "",
            "We bring productised demos and proof,",
            "and harvest the opportunities named."]),
        ("THE APC SIGNAL", "an emerging pull", [
            "Customers now ask for analytics-ready",
            "control — Los Pelambres (SAG APC),",
            "Caserones 'Fase 3' (flotation).",
            "",
            "A new signal to ride, not a default."]),
    ]
    cx = [20, 50, 80]
    CW, CY0, CH = 26, 44, 32
    for c, (name, sub, lines) in zip(cx, engines):
        x0 = c - CW / 2
        _node(ax, x0, CY0, CW, CH, PAPER)
        ax.plot([x0 + 2, x0 + 5.4], [CY0 + CH - 2.6, CY0 + CH - 2.6], color=ACCENT, lw=2, solid_capstyle="butt")
        ax.text(x0 + 2, CY0 + CH - 5.4, name, family=SERIF, fontsize=11, color=INK, fontweight="bold", va="center")
        ax.text(x0 + 2, CY0 + CH - 8.4, sub, family=SANS, fontsize=7.4, color=ACCENT, style="italic", va="center")
        for j, line in enumerate(lines):
            ax.text(x0 + 2, CY0 + CH - 12.0 - j * 2.55, line, family=SANS, fontsize=7.4, color=SECOND, va="center")

    # converge into one pipeline node
    BUS = 39.0
    for c in cx:
        ax.plot([c, c], [CY0, BUS], color=MUTED, lw=1.0, zorder=1)
    ax.plot([cx[0], cx[-1]], [BUS, BUS], color=MUTED, lw=1.0, zorder=1)
    ax.plot([50, 50], [BUS, 34.5], color=MUTED, lw=1.0, zorder=1)
    _node(ax, 33, 26.5, 34, 8.0, SLATE_FACE, edge=SLATE_LT, lw=0.9)
    ax.text(50, 31.3, "A QUALIFIED PROJECT PIPELINE", family=SANS, fontsize=8, color=SLATE, fontweight="bold", ha="center", va="center")
    ax.text(50, 28.4, "the metric Stjpe and the org already watch", family=SANS, fontsize=7.6, color=SECOND, style="italic", ha="center", va="center")

    _strip(ax, L, R, "OUR JOB",
           "Arm the channels already running so opportunities convert into funded projects.",
           ["Every engine is bigger than our team — we make each one sharper, not busier."])
    _foot(fig)
    return fig


# =============================================================================
#  5 · The value-capture instrument
# =============================================================================
def v5_value_bridge():
    fig, ax = _wide(); L, R = 4.5, 95.5
    _masthead(fig, "THE PLAN · VALUE CAPTURE", "One page that speaks two languages",
              "A small improvement, made legible to a plant manager and to our own P&L", x0=0.035, hl_in=0.62)

    # --- inputs (left) ---
    ax.text(L, 84.0, "INPUTS — ONE SHARED TEMPLATE", family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")
    inputs = ["Mill / line", "Tonnage rate", "Throughput uplift  ~1–2%", "Copper price"]
    iy = 74.0
    for it in inputs:
        _node(ax, L, iy - 4.6, 24, 5.0, PAPER, edge=HAIR, lw=0.8)
        ax.text(L + 1.8, iy - 2.1, it, family=SANS, fontsize=8.2, color=INK, va="center")
        iy -= 7.2

    # --- bridge (middle) ---
    ax.text(41.5, 60.5, "the calculator", family=SERIF, fontsize=9.5, color=SECOND, style="italic", ha="center", va="center")
    _arrow(ax, 30, 57.5, 52, 57.5, color=SLATE, lw=2.0)

    # --- outputs (right) ---
    ax.text(54, 84.0, "OUTPUTS — TWO AUDIENCES", family=SANS, fontsize=8, color=ACCENT, fontweight="bold", va="center")
    _node(ax, 54, 66.5, R - 54, 12.0, PAPER, edge=SLATE_LT, lw=1.0)
    ax.text(56, 75.0, "FOR THE CUSTOMER", family=SANS, fontsize=7.6, color=SLATE, fontweight="bold", va="center")
    ax.text(56, 71.4, "Extra copper, in dollars per year —", family=SERIF, fontsize=10.5, color=INK, va="center")
    ax.text(56, 68.4, "a number a plant manager can defend upward.", family=SANS, fontsize=7.8, color=SECOND, style="italic", va="center")

    _node(ax, 54, 51.5, R - 54, 12.0, SLATE_FACE, edge=SLATE_LT, lw=1.0)
    ax.text(56, 60.0, "FOR US", family=SANS, fontsize=7.6, color=SLATE, fontweight="bold", va="center")
    ax.text(56, 56.4, "Margin, pipeline and a price we can hold —", family=SERIF, fontsize=10.5, color=INK, va="center")
    ax.text(56, 53.4, "the North-Star metrics, straight from the same page.", family=SANS, fontsize=7.8, color=SECOND, style="italic", va="center")

    # north-star chips — evenly distributed across the full width
    ax.text(L, 36.5, "OUR NORTH STAR", family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")
    chips = ["Margin", "Project pipeline", "Headcount optimisation", "Efficiency"]
    gap = 3.0
    cw = ((R - L) - gap * (len(chips) - 1)) / len(chips)
    for k, ch in enumerate(chips):
        x0 = L + k * (cw + gap)
        _node(ax, x0, 29.5, cw, 5.0, "#ffffff", edge=SLATE_LT, lw=0.9)
        ax.text(x0 + cw / 2, 32.0, ch, family=SANS, fontsize=8.4, color=SLATE, fontweight="bold", ha="center", va="center")

    _strip(ax, L, R, "ONE PAGE, TWO LANGUAGES",
           "Built once, reused in every assessment, workshop and proposal — the ammunition the channels need.",
           ["It turns a technical uplift into the words a customer and our own management both act on."])
    _foot(fig)
    return fig


# =============================================================================
#  6 · Enable the sales team
# =============================================================================
def v5_sales():
    fig, ax = _wide(); L, R = 4.5, 95.5
    _masthead(fig, "THE PLAN · SALES ENABLEMENT", "Closer to Sales, by design",
              "It's on us to make the problems we solve legible — so Sales can win the work", x0=0.035, hl_in=0.62)

    # what we do (left band)
    ax.text(L, 84.5, "WHAT OPERATIONS MANAGEMENT OWES SALES", family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")
    dos = [
        "Plain-language framing of the problems each product solves",
        "Ready demos and value cases they can put in front of a customer",
        "Joint account planning — we bring the technical read, they bring the relationship",
    ]
    yy = 77.5
    for d in dos:
        ax.add_patch(Rectangle((L, yy - 0.3), 1.1, 0.5, facecolor=ACCENT, edgecolor="none", zorder=3))
        ax.text(L + 2.4, yy, d, family=SANS, fontsize=8.6, color=SECOND, va="center")
        yy -= 5.6

    ax.plot([L, R], [56.5, 56.5], color=HAIR, lw=0.8)

    # the two account managers (cards)
    ax.text(L, 52.5, "OUR SALES COUNTERPARTS", family=SANS, fontsize=8, color=ACCENT, fontweight="bold", va="center")
    cards = [
        ("Ignacio Morales", "Key Account Manager", "BHP  &  Codelco", "the two majors — where our references already live"),
        ("Mario Oestreicher", "Key Account Manager", "Private mining companies", "the rest of the field — Caserones and beyond"),
    ]
    cx = [L, 50.5]
    for x0, (name, role, accounts, note) in zip(cx, cards):
        _node(ax, x0, 24.5, 42.5, 24.0, PAPER, edge=SLATE_LT, lw=1.0)
        ax.text(x0 + 2.4, 44.0, name, family=SERIF, fontsize=13, color=INK, fontweight="bold", va="center")
        ax.text(x0 + 2.4, 40.4, role, family=SANS, fontsize=7.8, color=MUTED, fontweight="bold", va="center")
        ax.plot([x0 + 2.4, x0 + 6.0], [37.0, 37.0], color=ACCENT, lw=2, solid_capstyle="butt")
        ax.text(x0 + 2.4, 33.6, accounts, family=SERIF, fontsize=12, color=SLATE, fontweight="bold", va="center")
        ax.text(x0 + 2.4, 29.4, note, family=SANS, fontsize=7.8, color=SECOND, style="italic", va="center")

    _strip(ax, L, R, "THE PARTNERSHIP",
           "Sales opens and owns the relationship; we make them fluent in what we solve. Closer together, more projects won.",
           ["One slide, one habit: bring Sales in early, armed with the value-capture page."])
    _foot(fig)
    return fig


# =============================================================================
#  7 · How we scale delivery — two legs, mixed teams
# =============================================================================
def v5_operating():
    fig, ax = _wide(); L, R = 4.5, 95.5
    _masthead(fig, "THE PLAN · OPERATING MODEL", "Two legs: Build and Deploy",
              "We scale by building products a mixed team can install — not by cloning five people", x0=0.035, hl_in=0.62)

    # top node
    _node(ax, 38, 80, 24, 7.5, SLATE_FACE, edge=SLATE_LT, lw=0.9)
    ax.text(50, 83.7, "ADVANCED ANALYTICS", family=SANS, fontsize=8.5, color=SLATE, fontweight="bold", ha="center", va="center")
    ax.text(50, 81.4, "a small build-and-deploy engine", family=SANS, fontsize=7.4, color=SECOND, style="italic", ha="center", va="center")
    ax.plot([50, 50], [80, 76.5], color=MUTED, lw=1.0)
    ax.plot([27, 73], [76.5, 76.5], color=MUTED, lw=1.0)
    ax.plot([27, 27], [76.5, 73.5], color=MUTED, lw=1.0)
    ax.plot([73, 73], [76.5, 73.5], color=MUTED, lw=1.0)

    # two legs
    legs = [
        (5.0, "BUILD", "Solution Development", [
            "Turn hard problems and one-off wins into",
            "repeatable products and methods —",
            "the reusable core, the URT kit, the 'Lite'",
            "tiers, and the next solutions."]),
        (50.0, "DEPLOY", "Delivery at the plant", [
            "Install the productised solutions at sites",
            "via mixed teams — Analytics working with",
            "Simulation and spare APC / Process",
            "capacity."]),
    ]
    for x0, tag, name, lines in legs:
        _node(ax, x0, 45, 45, 28.5, PAPER, edge=HAIR, lw=0.9)
        ax.plot([x0 + 2.2, x0 + 5.6], [70.4, 70.4], color=ACCENT, lw=2, solid_capstyle="butt")
        ax.text(x0 + 2.2, 67.8, tag, family=SANS, fontsize=8, color=ACCENT, fontweight="bold", va="center")
        ax.text(x0 + 2.2, 64.2, name, family=SERIF, fontsize=12.5, color=INK, fontweight="bold", va="center")
        for j, line in enumerate(lines):
            ax.text(x0 + 2.2, 59.6 - j * 2.8, line, family=SANS, fontsize=7.8, color=SECOND, va="center")

    # proof callout under Deploy
    _node(ax, 50, 27.5, 45, 15.0, SLATE_FACE, edge=SLATE_LT, lw=0.9)
    ax.text(52.2, 39.0, "ALREADY WORKING", family=SANS, fontsize=7.4, color=SLATE, fontweight="bold", va="center")
    ax.text(52.2, 35.4, "Yesenia — a Simulation engineer with an", family=SERIF, fontsize=9.8, color=INK, va="center")
    ax.text(52.2, 32.4, "ML master's — is on her first analytics", family=SERIF, fontsize=9.8, color=INK, va="center")
    ax.text(52.2, 29.6, "project, and it is going well.", family=SERIF, fontsize=9.8, color=INK, va="center")

    # note under Build
    ax.text(7.2, 39.0, "THE CORE FIVE, PROTECTED", family=SANS, fontsize=7.4, color=MUTED, fontweight="bold", va="center")
    ax.text(7.2, 35.0, "Build time has to be defended, or the next", family=SANS, fontsize=7.8, color=SECOND, style="italic", va="center")
    ax.text(7.2, 32.2, "install eats it. Delivery becomes a machine", family=SANS, fontsize=7.8, color=SECOND, style="italic", va="center")
    ax.text(7.2, 29.4, "precisely so it can be handed off.", family=SANS, fontsize=7.8, color=SECOND, style="italic", va="center")

    _strip(ax, L, R, "HOW WE SCALE",
           "Un-used APC, Simulation and Process capacity becomes the implementers — the core team stays the engine.",
           ["Growth is more products a mixed team can install, not five people cloned into fifty."])
    _foot(fig)
    return fig


# =============================================================================
#  8 · The bench that carries it
# =============================================================================
def v5_bench():
    fig, ax = _wide(); L, R = 4.5, 95.5
    _masthead(fig, "THE PLAN · THE TEAM", "A small, complementary bench",
              "Real people already covering what the plan needs", x0=0.035, hl_in=0.62)

    people = [
        ("Nicolás Neira", "LEAD", ["Business & technical", "translation, roadmapping,", "customer & corporate", "navigation."]),
        ("José Rojas", "SENIOR DEPUTY", ["Strong with customers;", "runs the team when the", "lead is out. Prior APC-", "group experience."]),
        ("Nicolás Grágeda", "CREATIVE SPEARHEAD", ["The engine of the Build", "leg — resilient, inventive", "problem-solver.", ""]),
        ("Rafael Berrios", "RELIABLE EXECUTION", ["Persistent, resourceful", "delivery; finds his own", "way to finish the", "mission."]),
        ("Louise Schmidt", "ENGINEERING CRAFT", ["Computer scientist —", "Git, code quality,", "productisation; bridge to", "Adv. Instrumentation."]),
    ]
    colw = (R - L) / 5.0
    for i, (name, role, lines) in enumerate(people):
        x = L + i * colw + 1.2
        if i > 0:
            ax.plot([L + i * colw, L + i * colw], [30, 80], color=HAIR, lw=0.8)
        ax.plot([x, x + 3.2], [79.0, 79.0], color=ACCENT, lw=2, solid_capstyle="butt")
        ax.text(x, 75.6, name, family=SERIF, fontsize=11.5, color=INK, fontweight="bold", va="center")
        ax.text(x, 71.8, role, family=SANS, fontsize=7.0, color=ACCENT, fontweight="bold", va="center")
        for j, line in enumerate(lines):
            ax.text(x, 66.8 - j * 3.0, line, family=SANS, fontsize=8.0, color=SECOND, va="center")

    ax.text(L, 26.0, "+  mixed-team partners drawn from Simulation, APC and Process — the implementers when we scale.",
            family=SANS, fontsize=8.2, color=MUTED, style="italic", va="center")

    _strip(ax, L, R, "THE POINT",
           "A real, complementary team already covers what this plan asks of it.",
           ["Not a deck about the team — a plan the team can actually carry."])
    _foot(fig)
    return fig


# =============================================================================
#  9 · Adjacencies worth exploring
# =============================================================================
def v5_adjacencies():
    fig, ax = _wide(); L, R = 4.5, 95.5
    _masthead(fig, "THE PLAN · ADJACENCIES", "Two doors worth knocking on",
              "Connected opportunities to explore — carefully, because they're early and political", x0=0.035, hl_in=0.62)

    # centre node
    _node(ax, 38, 50, 24, 9.0, SLATE_FACE, edge=SLATE_LT, lw=1.0)
    ax.text(50, 55.6, "ADVANCED ANALYTICS", family=SANS, fontsize=8.2, color=SLATE, fontweight="bold", ha="center", va="center")
    ax.text(50, 53.0, "Honeywell Chile", family=SANS, fontsize=7.4, color=SECOND, style="italic", ha="center", va="center")

    # dotted bridges (exploratory)
    ax.plot([38, 27], [54.5, 54.5], color=MUTED, lw=1.1, ls=(0, (2.5, 2.5)), zorder=2)
    ax.plot([62, 73], [54.5, 54.5], color=MUTED, lw=1.1, ls=(0, (2.5, 2.5)), zorder=2)

    # left door
    _node(ax, L, 40, 22.5, 29.0, PAPER, edge=HAIR, lw=0.9)
    ax.text(L + 2.0, 65.6, "CORPORATE", family=SERIF, fontsize=11.5, color=INK, fontweight="bold", va="center")
    ax.text(L + 2.0, 62.2, "DEVELOPMENT CENTER", family=SERIF, fontsize=11.5, color=INK, fontweight="bold", va="center")
    ax.text(L + 2.0, 58.4, "around Smart APC Supervisor", family=SANS, fontsize=7.6, color=ACCENT, style="italic", va="center")
    for j, line in enumerate([
            "Reconnect and explore how the",
            "Chile team's field lessons could",
            "feed their product roadmap.",
            "",
            "To explore — not to reposition."]):
        ax.text(L + 2.0, 53.6 - j * 2.7, line, family=SANS, fontsize=7.8, color=SECOND, va="center")

    # right door
    _node(ax, 73, 40, 22.5, 29.0, PAPER, edge=HAIR, lw=0.9)
    ax.text(75, 65.6, "AGENTIC /", family=SERIF, fontsize=11.5, color=INK, fontweight="bold", va="center")
    ax.text(75, 62.2, "DEVELOPMENT TEAM", family=SERIF, fontsize=11.5, color=INK, fontweight="bold", va="center")
    ax.text(75, 58.4, "LLM tools · Experion Cognition", family=SANS, fontsize=7.6, color=ACCENT, style="italic", va="center")
    for j, line in enumerate([
            "A matrix or spin-off link, so",
            "Chile has ownership over agentic",
            "work — corporate and locally",
            "built alike.",
            "Introduce gently."]):
        ax.text(75, 53.6 - j * 2.7, line, family=SANS, fontsize=7.8, color=SECOND, va="center")

    ax.text(50, 33.0, "Dotted by design: bridges to open, not commitments made.",
            family=SERIF, fontsize=9.8, color=SECOND, style="italic", ha="center", va="center")

    _strip(ax, L, R, "WHY RAISE THEM NOW",
           "Both are early and political — the aim is to connect and learn, not to claim territory.",
           ["Named here so they're on the radar and can be tested at low cost, when the moment is right."])
    _foot(fig)
    return fig


# =============================================================================
#  10 · Funding without a budget — the one-page tracker
# =============================================================================
def v5_tracker():
    fig, ax = _wide(); L, R = 4.5, 95.5
    _masthead(fig, "THE PLAN · FUNDING & ACCOUNTABILITY", "Paid by projects, made accountable",
              "No new budget on day one — encapsulation rides installs already funded", x0=0.035, hl_in=0.62)

    ax.text(L, 84.5, "THE ONE-PAGE TRACKER — REVIEWED MONTHLY WITH STJPE & PABLO",
            family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")

    # column layout
    cols = [("ITEM", L), ("OWNER", 40), ("BILLED TO", 55), ("EXPECTED EFFECT", 71), ("STATUS", 89)]
    ytop = 78.0
    for name, x in cols:
        ax.text(x, ytop, name, family=SANS, fontsize=7.2, color=ACCENT, fontweight="bold", va="center")
    ax.plot([L, R], [ytop - 2.2, ytop - 2.2], color=INK, lw=0.9)

    rows = [
        ("Extract SAG reusable core v1", "Grágeda", "Andina install", "Time-to-deploy", "In progress"),
        ("Value-capture calculator", "Neira · Louise", "Assessment support", "Pipeline · margin", "Scoping"),
        ("URT integration kit v1", "Rojas", "Los Colorados", "Efficiency", "In progress"),
        ("'Lite' entry offer, defined", "Berrios", "Flotation follow-on", "Pipeline", "Next"),
    ]
    yy = ytop - 6.4
    for item, owner, billed, effect, status in rows:
        ax.text(L, yy, item, family=SANS, fontsize=8.0, color=INK, fontweight="bold", va="center")
        ax.text(40, yy, owner, family=SANS, fontsize=7.8, color=SECOND, va="center")
        ax.text(55, yy, billed, family=SANS, fontsize=7.8, color=SECOND, va="center")
        ax.text(71, yy, effect, family=SANS, fontsize=7.8, color=SLATE, fontweight="bold", va="center")
        ax.text(89, yy, status, family=SANS, fontsize=7.8, color=SECOND, style="italic", va="center")
        ax.plot([L, R], [yy - 3.1, yy - 3.1], color=HAIR, lw=0.7)
        yy -= 6.2

    ax.text(L, 45.5, "Each row: a named owner, the hours it bills to, and the effect it's expected to move —",
            family=SANS, fontsize=8.2, color=SECOND, style="italic", va="center")
    ax.text(L, 42.6, "good intentions become responsibilities. The review is the funding decision and the check-in, in one page.",
            family=SANS, fontsize=8.2, color=SECOND, style="italic", va="center")

    _strip(ax, L, R, "THE MECHANISM",
           "One page, once a month — the same object serves as our roadmap, our funding call, and your early-warning system.",
           ["When drift shows up here, Stjpe and Pablo can clear it before it costs a quarter."])
    _foot(fig)
    return fig


# =============================================================================
#  11 · The roadmap — short / mid / long
# =============================================================================
def v5_roadmap():
    fig, ax = _wide(); L, R = 4.5, 95.5
    _masthead(fig, "THE PLAN · ROADMAP", "Short, mid, long — what we'd commit to",
              "A horizon plan we can check against, month by month", x0=0.035, hl_in=0.62)

    horizons = [
        ("0–6 MONTHS", "make it real, cheaply", SLATE, [
            "Extract & harden SAG core v1 in live installs (tracked)",
            "Build the value-capture calculator",
            "Ship the URT integration kit v1",
            "Define the 'Lite' entry offer",
            "Stand up the tracker + monthly review"]),
        ("6–18 MONTHS", "prove it scales past us", "#6d8894", [
            "Run one install through a mixed / implementer team",
            "Reach ~3-month delivery, fewer senior hours",
            "Land 1–2 'Lite' entries and expand one",
            "Formalise the Build / Deploy split",
            "Open the Corporate Dev Center conversation"]),
        ("18–36 MONTHS", "a product factory", "#33505d", [
            "SAG · Flotation · Gains each productised",
            "Agentic as the next bet — MTTR, status, forecasts",
            "Invent here, deploy across the area",
            "Repeatably, across Chile / LatAm"]),
    ]
    # ascending baseline cue
    ax.plot([L, R], [22.5, 30.0], color=HAIR, lw=1.0, zorder=1)
    colw = (R - L) / 3.0
    for i, (tag, sub, col, items) in enumerate(horizons):
        x = L + i * colw + 1.0
        ax.add_patch(Circle((x + 1.0, 24.0 + i * 3.75), 1.0, facecolor=col, edgecolor=PAPER, lw=1.2, zorder=4))
        _node(ax, x, 40, colw - 3.0, 42.0, PAPER if i < 2 else SLATE_FACE, edge=SLATE_LT, lw=0.9)
        ax.add_patch(Rectangle((x, 78.0), colw - 3.0, 0.0, facecolor="none"))
        ax.text(x + 2.0, 78.3, tag, family=SERIF, fontsize=12.5, color=INK, fontweight="bold", va="center")
        ax.text(x + 2.0, 74.8, sub, family=SANS, fontsize=7.8, color=col if col != "#33505d" else SLATE, style="italic", fontweight="bold", va="center")
        ax.plot([x + 2.0, x + colw - 5.0], [72.2, 72.2], color=HAIR, lw=0.8)
        for j, line in enumerate(items):
            yy = 68.5 - j * 4.4
            ax.add_patch(Rectangle((x + 2.0, yy - 0.3), 1.0, 0.5, facecolor=col, edgecolor="none", zorder=3))
            ax.text(x + 4.0, yy, line, family=SANS, fontsize=7.7, color=SECOND, va="center")

    _strip(ax, L, R, "THE ARC",
           "Each horizon compounds the last: prove, then productise, then let the area deploy it at scale.",
           ["Nothing here needs a new budget to begin — only the decision to start and to track it."])
    _foot(fig)
    return fig


# =============================================================================
#  12 · The ask
# =============================================================================
def v5_ask():
    fig, ax = _wide(); L, R = 4.5, 95.5
    _masthead(fig, "THE PLAN · THE ASK", "What we're asking of you",
              "Not budget — alignment, a shared instrument, and two roadblocks cleared", x0=0.035, hl_in=0.62)

    asks = [
        ("01", "Align on the vision", "Agree with the one-paragraph view — or push back on it. That disagreement is the most valuable thing we can have early."),
        ("02", "Adopt the shared instrument", "Take the roadmap and the one-page tracker as ours — the object we review together each month."),
        ("03", "Meet monthly, clear the path", "A standing check-in so drift and roadblocks surface early, while they're still cheap to fix."),
    ]
    tops = [82, 68, 54]
    for (num, title, body), top in zip(asks, tops):
        ax.text(8, top - 3.0, num, family=SERIF, fontsize=26, color=SLATE_LT, fontweight="bold", ha="center", va="center")
        ax.text(15, top - 1.2, title, family=SERIF, fontsize=12.5, color=INK, fontweight="bold", va="center")
        ax.text(15, top - 5.0, body, family=SANS, fontsize=8.2, color=SECOND, va="center")
        if top != tops[-1]:
            ax.plot([15, R], [top - 8.5, top - 8.5], color=HAIR, lw=0.7)

    # the two roadblocks only they can clear
    _node(ax, L, 30, (R - L), 14.0, SLATE_FACE, edge=SLATE_LT, lw=0.9)
    ax.text(L + 2.4, 41.0, "THE TWO THINGS ONLY YOU CAN CLEAR", family=SANS, fontsize=8, color=SLATE, fontweight="bold", va="center")
    ax.text(L + 2.4, 37.0, "(a)  Let encapsulation be an accounted deliverable inside live projects.",
            family=SERIF, fontsize=10, color=INK, va="center")
    ax.text(L + 2.4, 33.4, "(b)  Open access to spare area capacity as implementers when we scale.",
            family=SERIF, fontsize=10, color=INK, va="center")

    _strip(ax, L, R, "AND FOR LATER",
           "The budget conversation comes later — earned by the tracker, not asked for today.",
           ["What we want now is a shared direction and a monthly habit."],
           accent=ACCENT, face=RED_FACE, edge=RED_EDGE)
    _foot(fig)
    return fig
