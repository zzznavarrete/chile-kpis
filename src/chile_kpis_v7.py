"""Chile KPIs — v7 builders: the minimalist Operating & Growth Plan deck.

A quiet, typographic, structured-but-box-free language for a pragmatic
operations-manager audience: hairline dividers instead of panels, round
milestone dots, restrained colour, and takeaways only where a point genuinely
needs underlining. Reuses the editorial palette + fonts from chile_kpis_helpers.
Figures are (12.8, 6.55). Layout lives here; per-line content is passed in from
the build script.
"""
import numpy as np
import matplotlib.pyplot as plt

from chile_kpis_helpers import INK, SECOND, MUTED, HAIR, PAPER, ACCENT, SLATE, SLATE_LT, SERIF, SANS

FW, FH = 12.8, 6.55
BRAND = "HONEYWELL  ·  ADVANCED ANALYTICS — CHILE"


# ---- primitives -------------------------------------------------------------
def _wide():
    fig = plt.figure(figsize=(FW, FH))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
    return fig, ax


def _head(fig, eyebrow, title, subtitle=None, marker=None):
    H, W = fig.get_figheight(), fig.get_figwidth()
    x0, x1 = 0.035, 0.965
    yf = lambda inch: 1 - inch / H
    fig.text(x0, yf(0.20), BRAND, family=SANS, fontsize=7.3, color=MUTED, fontweight="bold", va="center")
    if marker:
        fig.text(x1, yf(0.20), marker, family=SANS, fontsize=7.3, color=MUTED, va="center", ha="right")
    fig.add_artist(plt.Line2D([x0, x1], [yf(0.34), yf(0.34)], color=ACCENT, lw=1.8,
                              transform=fig.transFigure, clip_on=False))
    fig.text(x0, yf(0.56), eyebrow.upper(), family=SANS, fontsize=8.8, color=ACCENT, fontweight="bold", va="center")
    lines = title if isinstance(title, (list, tuple)) else [title]
    for j, ln in enumerate(lines):
        fig.text(x0, yf(0.86 + j * 0.30), ln, family=SERIF, fontsize=15, color=INK, fontweight="bold", va="center")
    if subtitle:
        yb = 0.86 + len(lines) * 0.30
        fig.text(x0, yf(yb), subtitle, family=SERIF, fontsize=9.5, color=SECOND, style="italic", va="center")


def _foot(fig, text):
    fig.text(0.965, 0.011, text, family=SANS, fontsize=6.6, color=MUTED, ha="right")


def _dot(ax, x, y, color, s=95, edge=PAPER):
    ax.scatter([x], [y], s=s, c=[color], edgecolors=edge, linewidths=1.3, zorder=4)


def _rule(ax, x0, x1, y, color=HAIR, lw=0.8):
    ax.plot([x0, x1], [y, y], color=color, lw=lw, zorder=1)


def _signal(ax, L, R, label, text, y=11.8):
    _rule(ax, L, R, y + 3.7)
    ax.text(L, y, label, family=SANS, fontsize=7.4, color=ACCENT, fontweight="bold", va="center")
    ax.text(L + 22, y, text, family=SERIF, fontsize=9.6, color=INK, va="center")


def _aim(ax, L, R, text, y=76.5):
    ax.text(L, y, "THE AIM", family=SANS, fontsize=7.6, color=MUTED, fontweight="bold", va="center")
    ax.text(L + 11, y, text, family=SERIF, fontsize=10.5, color=INK, va="center")
    _rule(ax, L, R, y - 3.6)


# The six lines fall into four moves; each line keeps its group's colour everywhere
# (map slide, per-line tracker, unified plan) so the audience never loses the plot.
GROW, EXPLORE_C, SUSTAIN_C = ACCENT, "#6d8894", "#33505d"
LINE_COLORS = {1: SLATE, 2: SLATE, 3: SLATE, 4: GROW, 5: EXPLORE_C, 6: SUSTAIN_C}


def _tracker(ax, current):
    """Bottom-centre ladder of the six lines, the current one lit — keeps the
    audience oriented while we walk the plan line by line."""
    xs = [50 + (i - 2.5) * 4.6 for i in range(6)]
    for i, x in enumerate(xs):
        n = i + 1
        if n == current:
            ax.scatter([x], [5.4], s=210, c=[LINE_COLORS[n]], edgecolors=[PAPER], linewidths=1.2, zorder=4)
            ax.text(x, 5.35, str(n), family=SANS, fontsize=7, color="#ffffff",
                    fontweight="bold", ha="center", va="center", zorder=5)
        else:
            ax.scatter([x], [5.4], s=110, c=[PAPER], edgecolors=[HAIR], linewidths=1.1, zorder=4)
            ax.text(x, 5.35, str(n), family=SANS, fontsize=6, color=MUTED,
                    ha="center", va="center", zorder=5)


# =============================================================================
#  Per-dimension roadmap — structured, box-free phased plan (1–3 / 3–6 / 6–12)
# =============================================================================
def v7_line_roadmap(eyebrow, title, aim, phases, results=None, signal=None, marker=None, foot=None, progress=None):
    """phases : 3 × (phase_label, headline, [3 action lines]).
    results : optional 3 × str (the outcome by the end of each phase).
    signal  : optional (label, text) — one quiet underline-the-point line.
    progress: optional 1..6 — lights that line on the bottom tracker ladder."""
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, eyebrow, title, marker=marker)
    _aim(ax, L, R, aim)

    xcol = [7.5, 39.5, 71.5]
    seps = [36.0, 68.0]
    for sx in seps:
        _rule(ax, sx, sx, 20.0, color=HAIR, lw=0.8)   # thin vertical column dividers
        ax.plot([sx, sx], [20, 68.5], color=HAIR, lw=0.8, zorder=1)
    for i, ((plabel, headline, actions), x) in enumerate(zip(phases, xcol)):
        col = ACCENT if i == 0 else SLATE
        _dot(ax, x + 0.6, 66.6, col, s=70)
        ax.text(x + 3.0, 66.4, plabel, family=SANS, fontsize=8.6, color=col, fontweight="bold", va="center")
        ax.text(x, 59.5, headline, family=SERIF, fontsize=11.5, color=INK, fontweight="bold", va="center")
        for j, a in enumerate(actions):
            yy = 53.5 - j * 4.6
            ax.plot([x, x + 1.4], [yy, yy], color=SLATE_LT, lw=1.7, solid_capstyle="butt")
            ax.text(x + 2.6, yy, a, family=SANS, fontsize=8.2, color=SECOND, va="center")
        if results:
            ax.text(x, 30.0, "BY THEN", family=SANS, fontsize=6.6, color=MUTED, fontweight="bold", va="center")
            ax.text(x, 26.3, results[i], family=SERIF, fontsize=8.8, color=SLATE, style="italic", va="center")
    _rule(ax, L, R, 34.5)

    if signal:
        _signal(ax, L, R, signal[0], signal[1])
    if progress:
        _tracker(ax, progress)
    _foot(fig, foot or "Advanced Analytics — Honeywell Chile · a working plan, reviewed monthly")
    return fig


# =============================================================================
#  Where we stand — portfolio + momentum
# =============================================================================
def v7_where_we_stand(marker=None):
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "Where we stand",
          "Three proven project-products, spreading across both majors — delivery is the limit, not demand",
          marker=marker)

    # left: the portfolio
    ax.text(L, 74.0, "THE PORTFOLIO", family=SANS, fontsize=7.6, color=ACCENT, fontweight="bold", va="center")
    prods = [
        ("Adaptive SAG APC", "flagship · proven", "+1–2% throughput above APC", "Escondida ×3, Andina; 3 in pipeline"),
        ("Adaptive Flotation APC", "emerging", "'Lite' scope in 5.5 wks vs ~5 mo", "Escondida (2 lines); Caserones signal"),
        ("Adaptive Gains", "early", "keeps APC controllers tuned", "a few installs, riding SAG / Flotation"),
    ]
    yy = 66.0
    for name, tag, result, where in prods:
        ax.text(L, yy, name, family=SERIF, fontsize=12, color=INK, fontweight="bold", va="center")
        ax.text(L + 21.5, yy, tag, family=SANS, fontsize=7.4, color=MUTED, style="italic", va="center")
        ax.text(L, yy - 3.4, result, family=SANS, fontsize=8.4, color=SECOND, va="center")
        ax.text(L, yy - 6.2, where, family=SANS, fontsize=7.6, color=MUTED, va="center")
        _rule(ax, L, 44, yy - 9.0)
        yy -= 12.5

    # divider
    ax.plot([48, 48], [22, 76], color=HAIR, lw=0.8)

    # right: momentum
    RX = 52
    ax.text(RX, 74.0, "MOMENTUM", family=SANS, fontsize=7.6, color=ACCENT, fontweight="bold", va="center")
    kpis = [("2", "majors engaged — BHP & Codelco"), ("4", "sites live or landing"),
            ("4+", "sites in the pipeline"), ("3", "Adaptive products in the field")]
    yy = 66.0
    for v, lab in kpis:
        ax.text(RX, yy, v, family=SERIF, fontsize=18, color=INK, fontweight="bold", va="center")
        ax.text(RX + 9, yy, lab, family=SANS, fontsize=8.6, color=SECOND, va="center")
        yy -= 9.5
    ax.text(RX, 27.0, "Escondida · Andina · Los Pelambres · Collahuasi · El Teniente · Caserones",
            family=SANS, fontsize=7.8, color=MUTED, style="italic", va="center")

    _signal(ax, L, R, "THE POINT",
            "momentum is real across both majors — the binding constraint is our capacity to deliver, not demand.")
    _foot(fig, "Advanced Analytics — Honeywell Chile · results as reported by the team")
    return fig


# =============================================================================
#  The core move — project → product economics
# =============================================================================
def v7_core_move(marker=None):
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "The core move",
          "Turn each install from a hand-build into a product — and free ~40% of the effort per site",
          marker=marker)
    _aim(ax, L, R, "Build the reusable core once; only the per-site layer should repeat.")

    # today vs productised — a light two-line comparison (no boxes)
    ax.text(L, 66.0, "EFFORT PER INSTALL", family=SANS, fontsize=7.6, color=MUTED, fontweight="bold", va="center")
    def band(y, tag, months, pm, frac, col):
        ax.text(L, y + 2.4, tag, family=SANS, fontsize=8, color=INK, fontweight="bold", va="center")
        ax.plot([L, L + 60 * frac], [y - 1.2, y - 1.2], color=col, lw=7.0, solid_capstyle="butt", zorder=3)
        ax.text(L + 60 * frac + 2.5, y - 1.2, f"~{pm} person-months  ·  ~{months} months elapsed",
                family=SANS, fontsize=8.4, color=SECOND, va="center")
    band(60.0, "TODAY — hand-built", 5, 9.4, 9.4 / 9.4, SLATE_LT)
    band(50.0, "PRODUCTIZED — reusable core + thin per-site", 3, 5.6, 5.6 / 9.4, SLATE)

    # three plain figures
    figs = [("−40%", "effort per install"), ("~1.7×", "installs a year, same team"), ("5 to 3 mo", "elapsed per install")]
    xx = [L, 34, 62]
    for (big, lab), x in zip(figs, xx):
        ax.text(x, 38.0, big, family=SERIF, fontsize=22, color=ACCENT if big == "−40%" else INK, fontweight="bold", va="center")
        ax.text(x, 32.0, lab, family=SANS, fontsize=8.0, color=SECOND, va="center")
    ax.text(L, 24.5, "Person-month ≈ 8 h/day × ~21.5 business days ≈ 172 h · derived from the typical project shape · illustrative.",
            family=SANS, fontsize=7.2, color=MUTED, style="italic", va="center")

    _signal(ax, L, R, "WHY IT MATTERS",
            "every month freed is capacity for the next account — this is how five people cover a growing pipeline.")
    _foot(fig, "Advanced Analytics — Honeywell Chile · figures derived / illustrative")
    return fig


# =============================================================================
#  The six lines of action — the map
# =============================================================================
def v7_six_lines(marker=None):
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "The plan",
          "Six lines of action, four moves — each line detailed on the pages that follow",
          marker=marker)
    lines = [
        ("1", "Portfolio", "manage the project-products as one growing asset", "BUILD & DELIVER"),
        ("2", "Productize", "build the reusable core once, reuse it everywhere", None),
        ("3", "Operating model", "split Build from Deploy; install with mixed teams", None),
        ("4", "Go-to-market", "convert the assessments, workshops and Sales we already run", "GROW"),
        ("5", "Frontier", "test agentic tools and reconnect Smart APC — bounded and measured", "EXPLORE"),
        ("6", "Funding & cadence", "fund inside projects; one page, reviewed monthly", "SUSTAIN"),
    ]
    yy = 70.0
    for num, name, what, group in lines:
        col = LINE_COLORS[int(num)]
        ax.plot([L - 0.9, L - 0.9], [yy - 2.4, yy + 2.4], color=col, lw=2.6, solid_capstyle="butt")
        ax.text(L + 1.2, yy, num, family=SERIF, fontsize=20, color=col, fontweight="bold", va="center", ha="center")
        ax.text(L + 6.5, yy, name, family=SERIF, fontsize=14, color=INK, fontweight="bold", va="center")
        ax.text(L + 34, yy, what, family=SANS, fontsize=9.5, color=SECOND, va="center")
        if group:
            ax.text(R, yy, group, family=SANS, fontsize=7.2, color=col, fontweight="bold", va="center", ha="right")
        _rule(ax, L, R, yy - 4.6)
        yy -= 9.0

    ax.text(L, 12.0, "Each line is grounded, self-funding where it can be, and reviewed on the same monthly page.",
            family=SERIF, fontsize=9.6, color=SLATE, style="italic", va="center")
    _foot(fig, "Advanced Analytics — Honeywell Chile · the plan, at a glance")
    return fig


# =============================================================================
#  Sales channel — actions to connect with & support the KAMs
# =============================================================================
def v7_sales(marker=None):
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "Line 4, in detail · sales channel",
          "Partner with the key account managers — shared plans, shared proof, shared wins",
          marker=marker)

    # counterparts
    ax.text(L, 74.5, "OUR COUNTERPARTS", family=SANS, fontsize=7.6, color=ACCENT, fontweight="bold", va="center")
    ax.text(L, 70.4, "Ignacio Morales", family=SERIF, fontsize=11, color=INK, fontweight="bold", va="center")
    ax.text(L + 15.5, 70.4, "KAM · BHP & Codelco — where our references live", family=SANS, fontsize=8.2, color=SECOND, va="center")
    ax.text(L, 66.4, "Mario Oestreicher", family=SERIF, fontsize=11, color=INK, fontweight="bold", va="center")
    ax.text(L + 15.5, 66.4, "KAM · private mining — Caserones and the wider field", family=SANS, fontsize=8.2, color=SECOND, va="center")
    _rule(ax, L, R, 62.0)

    phases = [
        ("1–3 MONTHS", "Get on the same page", [
            "Give each KAM a one-page 'what we solve & for whom'",
            "A demo kit they can show without us in the room",
            "Map our live accounts to each KAM's coverage"]),
        ("3–6 MONTHS", "Show up together", [
            "Join KAM account plans for the top three accounts",
            "Co-prepare 2–3 proposals with a value-capture page",
            "Debrief wins and losses with them, honestly"]),
        ("6–12 MONTHS", "Make it a habit", [
            "A standing monthly sync with the two KAMs",
            "A shared, simple pipeline view we both trust",
            "Feed field results back so they sell with evidence"]),
    ]
    xcol = [7.5, 39.5, 71.5]
    for sx in (36.0, 68.0):
        ax.plot([sx, sx], [22, 57.5], color=HAIR, lw=0.8, zorder=1)
    for i, ((plabel, headline, actions), x) in enumerate(zip(phases, xcol)):
        col = ACCENT if i == 0 else SLATE
        _dot(ax, x + 0.6, 55.6, col, s=70)
        ax.text(x + 3.0, 55.4, plabel, family=SANS, fontsize=8.6, color=col, fontweight="bold", va="center")
        ax.text(x, 49.0, headline, family=SERIF, fontsize=11, color=INK, fontweight="bold", va="center")
        for j, a in enumerate(actions):
            yy = 43.5 - j * 4.6
            ax.plot([x, x + 1.4], [yy, yy], color=SLATE_LT, lw=1.7, solid_capstyle="butt")
            ax.text(x + 2.6, yy, a, family=SANS, fontsize=8.1, color=SECOND, va="center")

    _signal(ax, L, R, "ON TRACK WHEN",
            "the KAMs bring us into opportunities early — because Adaptive proof helps them win the account.")
    _tracker(ax, 4)
    _foot(fig, "Advanced Analytics — Honeywell Chile · Sales owns the relationship; we bring the products and the proof")
    return fig


# =============================================================================
#  Assessments — a pragmatic before / during / after playbook
# =============================================================================
def v7_assessments(marker=None):
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "Line 4, in detail · assessments",
          "A pragmatic playbook to turn assessments into adopted Advanced-Analytics work",
          marker=marker)
    _aim(ax, L, R, "Leave every assessment with a costed AA next step — not just a list of gaps.")

    stages = [
        ("BEFORE", "come prepared", [
            "Keep an AA opportunity catalogue mapping",
            "common plant gaps to a specific Adaptive product",
            "Ready demos + value-capture templates per process",
            "A short data & OT/URT readiness checklist"]),
        ("DURING", "translate, in the room", [
            "Turn each gap named into a concrete Adaptive",
            "project-product, not a generic 'analytics' idea",
            "Quantify value on the spot; flag prerequisites honestly",
            "Pick one low-risk 'quick win' to anchor momentum"]),
        ("AFTER", "convert to adoption", [
            "Hand over a costed step: product, expected value,",
            "prerequisites, ~timeline",
            "Propose a 'Lite' pilot and set a follow-up cadence",
            "Feed the outcome back into the catalogue"]),
    ]
    xcol = [7.5, 39.5, 71.5]
    for sx in (36.0, 68.0):
        ax.plot([sx, sx], [22, 68.5], color=HAIR, lw=0.8, zorder=1)
    for i, ((tag, sub, lines), x) in enumerate(zip(stages, xcol)):
        _dot(ax, x + 0.6, 66.6, SLATE, s=70)
        ax.text(x + 3.0, 66.4, tag, family=SANS, fontsize=9.4, color=INK, fontweight="bold", va="center")
        ax.text(x + 3.0, 62.6, sub, family=SANS, fontsize=7.6, color=ACCENT, style="italic", va="center")
        for j, a in enumerate(lines):
            yy = 56.5 - j * 4.0
            ax.text(x, yy, a, family=SANS, fontsize=7.9, color=SECOND, va="center")

    _signal(ax, L, R, "ADOPTION, MEASURED",
            "each assessment should exit with at least one funded pilot or a committed follow-up.")
    _tracker(ax, 4)
    _foot(fig, "Advanced Analytics — Honeywell Chile · assessment = the paid gap-analysis run with Stjpe's area")
    return fig


# =============================================================================
#  The unified plan — six lines × three horizons on one page
# =============================================================================
def v7_unified(marker=None):
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "The plan, unified",
          "The whole plan on one page — six lines of action across three horizons",
          marker=marker)

    hcols = [("1–3 MONTHS", 35), ("3–6 MONTHS", 56), ("6–12 MONTHS", 77)]
    ax.text(L, 73.5, "FOUR MOVES", family=SANS, fontsize=7.0, color=MUTED, fontweight="bold", va="center")
    ax.text(16.5, 73.5, "SIX LINES", family=SANS, fontsize=7.0, color=MUTED, fontweight="bold", va="center")
    for h, x in hcols:
        ax.text(x, 73.5, h, family=SANS, fontsize=7.6, color=ACCENT, fontweight="bold", va="center")
    _rule(ax, L, R, 71.5, color=INK, lw=0.9)
    rows = [
        (1, "Portfolio", "baseline the portfolio", "add the next product", "a managed portfolio"),
        (2, "Productize", "extract the reusable core", "prove reuse, cut the time", "widen the product line"),
        (3, "Operating model", "name the two legs", "prove the hand-off", "deploy from spare capacity"),
        (4, "Go-to-market", "arm the channels", "work the live channels", "a repeatable land-and-expand"),
        (5, "Frontier", "scope one PoC", "prove one thing, measured", "fold in what works"),
        (6, "Funding & cadence", "stand up the rhythm", "show the return", "earn the investment"),
    ]
    xs = [35, 56, 77]
    row_y = {}
    yy = 66.5
    for n, name, c0, c1, c2 in rows:
        row_y[n] = yy
        ax.text(16.5, yy, name, family=SERIF, fontsize=10.5, color=INK, fontweight="bold", va="center")
        for x, c in zip(xs, [c0, c1, c2]):
            ax.text(x, yy, c, family=SANS, fontsize=8.3, color=SECOND, va="center")
        _rule(ax, 16.5, R, yy - 4.4)
        yy -= 8.6
    # the four moves, grouping the lines at the left margin
    groups = [(("BUILD &", "DELIVER"), SLATE, 1, 3), (("GROW",), ACCENT, 4, 4),
              (("EXPLORE",), EXPLORE_C, 5, 5), (("SUSTAIN",), SUSTAIN_C, 6, 6)]
    for labels, col, n0, n1 in groups:
        y0, y1 = row_y[n1] - 2.6, row_y[n0] + 2.6
        ax.plot([14.2, 14.2], [y0, y1], color=col, lw=2.4, solid_capstyle="butt")
        yc = (y0 + y1) / 2
        for j, lab in enumerate(labels):
            ax.text(L, yc + (len(labels) - 1) * 1.4 - j * 2.8, lab, family=SANS,
                    fontsize=6.9, color=col, fontweight="bold", va="center")

    _signal(ax, L, R, "THE THROUGH-LINE",
            "prove, then productize, then let the area deploy — each horizon compounds the last, none needs new budget to begin.")
    _foot(fig, "Advanced Analytics — Honeywell Chile · a working plan to check against, month by month")
    return fig


# =============================================================================
#  Next steps — the pragmatic close
# =============================================================================
def v7_next_steps(marker=None):
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "Next steps",
          "What I need from you — align, a shared page, and two blockers cleared",
          marker=marker)

    asks = [
        ("Align on the six lines", "agree with the direction, or tell me where it's wrong — early is cheap."),
        ("Adopt the one-page tracker", "the same page is our roadmap, our funding call, and our monthly check-in."),
        ("Clear two blockers", "let core-extraction be an accounted deliverable inside live installs; open spare capacity as implementers when we scale."),
    ]
    yy = 66.0
    for i, (title, body) in enumerate(asks, 1):
        ax.text(L + 1.0, yy, str(i), family=SERIF, fontsize=22, color=SLATE_LT, fontweight="bold", va="center", ha="center")
        ax.text(L + 6.5, yy + 0.4, title, family=SERIF, fontsize=13.5, color=INK, fontweight="bold", va="center")
        ax.text(L + 6.5, yy - 4.2, body, family=SANS, fontsize=9.0, color=SECOND, va="center")
        _rule(ax, L, R, yy - 8.2)
        yy -= 13.5

    ax.text(L, 20.0, "NORTH STAR", family=SANS, fontsize=7.4, color=MUTED, fontweight="bold", va="center")
    ax.text(L + 13, 20.0, "Margin  ·  project pipeline  ·  headcount optimisation  ·  efficiency",
            family=SERIF, fontsize=10, color=SLATE, va="center")

    _signal(ax, L, R, "AND FOR LATER",
            "the budget conversation comes later — earned by the tracker, not asked for today.")
    _foot(fig, "Advanced Analytics — Honeywell Chile · Nicolás Neira Navarrete")
    return fig


# =============================================================================
#  Where we come from — the journey
# =============================================================================
def v7_journey(marker=None):
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "Where we come from",
          "Seven years building analytics inside real plants — from Codelco's first recommender to three Adaptive products",
          marker=marker)

    sy = 57.0
    ax.plot([L, R - 1.0], [sy, sy], color=HAIR, lw=1.1, zorder=1)
    ax.text(R + 0.2, sy, "›", family=SANS, fontsize=13, color=MUTED, va="center", ha="center")
    milestones = [
        ("2019", "First recommender · DET", ["McKinsey & Codelco El Teniente:", "the first recommendation", "system inside Codelco"]),
        ("2020–21", "Smart APC Supervisor", ["our first product, built with", "the Corporate Dev Center"]),
        ("2022", "Gold Fields · first socket", ["first python-socket APC", "integration, with adaptive", "adjustments"]),
        ("2023", "Adaptive is born", ["the Adaptive approach lands at", "BHP Escondida —", "Adaptive SAG APC"]),
        ("2024–25", "Proven & spreading", ["Escondida, then Andina;", "a Flotation 'Lite' follows"]),
        ("2026 · now", "Three products, majors", ["real traction — but every", "install is still hand-built"]),
    ]
    xcol = [5.5, 20.9, 36.3, 51.7, 67.1, 82.5]
    for i, ((yr, name, lines), x) in enumerate(zip(milestones, xcol)):
        last = (i == len(milestones) - 1)
        col = ACCENT if last else SLATE
        _dot(ax, x + 0.5, sy, col, s=95 if last else 70)
        ax.text(x, sy + 5.4, yr, family=SANS, fontsize=8.4, color=col, fontweight="bold", va="center")
        ax.text(x, sy - 5.4, name, family=SERIF, fontsize=9.6, color=INK, fontweight="bold", va="center")
        for j, ln in enumerate(lines):
            ax.text(x, sy - 9.8 - j * 3.0, ln, family=SANS, fontsize=7.2, color=SECOND, va="center")

    _signal(ax, L, R, "WHERE WE'RE HEADING",
            "turn what already works into a repeatable engine — that is the plan on the pages that follow.")
    _foot(fig, "Advanced Analytics — Honeywell Chile · the team's arc, in brief")
    return fig


# =============================================================================
#  The portfolio — what we've built
# =============================================================================
def v7_portfolio(marker=None):
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "What we've built",
          "Three Adaptive project-products — one interpretable method, proven on real plants",
          marker=marker)

    cols = [("PRODUCT", L), ("WHAT IT OPTIMISES", 30), ("PROVEN RESULT", 55), ("WHERE IT RUNS", 76)]
    for name, x in cols:
        ax.text(x, 71.5, name, family=SANS, fontsize=7.0, color=ACCENT, fontweight="bold", va="center")
    _rule(ax, L, R, 69.5, color=INK, lw=0.9)
    rows = [
        ("Adaptive SAG APC", "flagship · proven", "maps SAG power/pressure", "+1–2% throughput above APC", "Escondida ×3, Andina; +3 in pipeline"),
        ("Adaptive Flotation APC", "emerging", "flotation recovery & stability", "'Lite' scope in 5.5 wks vs ~5 mo", "Escondida (2 lines); Caserones signal"),
        ("Adaptive Gains", "early", "keeps APC controllers tuned", "sustains control performance", "a few installs, riding SAG / Flotation"),
    ]
    yy = 63.0
    for name, tag, opt, result, where in rows:
        ax.text(L, yy, name, family=SERIF, fontsize=12, color=INK, fontweight="bold", va="center")
        ax.text(L, yy - 3.6, tag, family=SANS, fontsize=7.2, color=MUTED, style="italic", va="center")
        ax.text(30, yy, opt, family=SANS, fontsize=8.2, color=SECOND, va="center")
        ax.text(55, yy, result, family=SANS, fontsize=8.2, color=INK, fontweight="bold", va="center")
        ax.text(76, yy, where, family=SANS, fontsize=7.8, color=SECOND, va="center")
        _rule(ax, L, R, yy - 7.0)
        yy -= 12.5

    ax.text(L, 24.0, "THE PATTERN", family=SANS, fontsize=7.4, color=MUTED, fontweight="bold", va="center")
    ax.text(L + 13, 24.0, "one method behind all three — map a real process relationship, keep it interpretable, deploy it on the OT network.",
            family=SERIF, fontsize=9.6, color=INK, va="center")

    _signal(ax, L, R, "THE POINT",
            "we don't sell 'analytics' — we sell a specific, explainable improvement an operator can trust.")
    _foot(fig, "Advanced Analytics — Honeywell Chile · results as reported by the team")
    return fig


# =============================================================================
#  Momentum — where it's landing
# =============================================================================
def v7_momentum(marker=None):
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "Where it's landing",
          "Momentum spans both majors — prove it at one plant, and the cluster becomes the pipeline",
          marker=marker)

    kpis = [("2", "majors"), ("4", "live / landing"), ("4+", "in pipeline"), ("3", "products")]
    xk = [L, 20, 38, 56]
    for (v, lab), x in zip(kpis, xk):
        ax.text(x, 72.0, v, family=SERIF, fontsize=17, color=ACCENT, fontweight="bold", va="center")
        ax.text(x + 6.5, 72.0, lab, family=SANS, fontsize=8.2, color=SECOND, va="center")
    _rule(ax, L, R, 67.5, color=INK, lw=0.9)

    rows = [
        ("Escondida · Laguna Seca", "BHP", "Adaptive SAG APC", "Deployed — now Support & C.I."),
        ("Escondida · Los Colorados", "BHP", "Adaptive SAG APC", "Deploying — SAG1 + SAG2"),
        ("Codelco Andina", "Codelco", "Adaptive SAG APC", "Landing — first deployment"),
        ("Los Pelambres", "Antofagasta", "Adaptive SAG APC", "Pilot — asked for analytics-ready control"),
        ("Collahuasi · El Teniente", "Glencore · Codelco", "Adaptive SAG APC", "Proposal · value-capture study"),
        ("Caserones", "private", "Adaptive Flotation APC", "Signal — 'Fase 3' flotation request"),
    ]
    yy = 62.0
    for site, op, prod, stage in rows:
        ax.text(L, yy, site, family=SERIF, fontsize=10, color=INK, fontweight="bold", va="center")
        ax.text(35, yy, op, family=SANS, fontsize=7.8, color=MUTED, va="center")
        ax.text(52, yy, prod, family=SANS, fontsize=7.8, color=SECOND, va="center")
        ax.text(74, yy, stage, family=SANS, fontsize=7.8, color=SECOND, va="center")
        _rule(ax, L, R, yy - 4.0)
        yy -= 7.4

    _signal(ax, L, R, "THE POINT",
            "the constraint is our capacity to deliver, not demand — density in the north turns each win into the next.")
    _foot(fig, "Advanced Analytics — Honeywell Chile · pipeline stage is the team's current read")
    return fig


# =============================================================================
#  Why now — the opportunity
# =============================================================================
def v7_opportunity(marker=None):
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "Why now",
          "A market to capture, not to create — three forces line up in our favour",
          marker=marker)

    forces = [
        ("Margins are squeezed", "Chile's cost advantage is eroding; cost-out is the priority — not discretionary IT spend."),
        ("The lever is the plant", "Throughput, recovery and energy — exactly where APC and analytics act on the process."),
        ("The buyers are already asking", "Assessments, division workshops, and APC customers pulling for analytics-ready control."),
    ]
    yy = 63.0
    for i, (t, b) in enumerate(forces, 1):
        ax.text(L + 1.0, yy, str(i), family=SERIF, fontsize=20, color=SLATE_LT, fontweight="bold", va="center", ha="center")
        ax.text(L + 6.5, yy + 0.3, t, family=SERIF, fontsize=13, color=INK, fontweight="bold", va="center")
        ax.text(L + 6.5, yy - 4.4, b, family=SANS, fontsize=9.2, color=SECOND, va="center")
        _rule(ax, L, R, yy - 8.6)
        yy -= 14.0

    _signal(ax, L, R, "THE READ",
            "interpretable, plant-embedded analytics is cost-out — the kind of spend that survives a squeeze.")
    _foot(fig, "Advanced Analytics — Honeywell Chile · market context (Chile copper), condensed")
    return fig


# =============================================================================
#  Why we win — positioning
# =============================================================================
def v7_positioning(marker=None):
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "Why we win",
          "We compete on trust and proximity — not on raw algorithm horsepower",
          marker=marker)

    edges = [
        ("Interpretable", "operators see what it does and why — trust is what installs it on a failure-intolerant plant"),
        ("OT / URT-native", "the model runs embedded in the controller, where mining runs — not in the cloud"),
        ("On plants we already run", "the Adaptive layer rides our installed APC base; we're already inside the accounts"),
        ("Reference density", "prove at one plant and the neighbours become viable — the northern cluster does the selling"),
    ]
    yy = 64.0
    for t, b in edges:
        _dot(ax, L + 1.0, yy, SLATE, s=64)
        ax.text(L + 4.5, yy + 0.2, t, family=SERIF, fontsize=12, color=INK, fontweight="bold", va="center")
        ax.text(L + 32, yy + 0.2, b, family=SANS, fontsize=8.6, color=SECOND, va="center")
        _rule(ax, L, R, yy - 5.0)
        yy -= 10.5

    _signal(ax, L, R, "THE EDGE",
            "these are hard for a challenger to copy — and they compound the longer we hold them.")
    _foot(fig, "Advanced Analytics — Honeywell Chile · positioning is this team's assessment")
    return fig


# =============================================================================
#  The ambition — the vision closer
# =============================================================================
def v7_vision(marker=None):
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "Where this goes",
          "Make Adaptive the default, win the market at home — then take the engine abroad",
          marker=marker)

    items = [
        ("NOW / NEXT", "Adaptive by default",
         "Every APC we deliver carries ML where it adds value — Adaptive, not optional.", 90),
        ("THE MARKET", "Win concentrator analytics in Chile",
         "The reference the whole market is measured against.", 150),
        ("THE HORIZON", "Export the engine",
         "The same repeatable playbook — new regions, new continents.", 240),
    ]
    ax.plot([L + 1.4, L + 1.4], [23, 63], color=HAIR, lw=1.0, zorder=1)
    yy = 60.0
    for i, (tag, head, body, s) in enumerate(items):
        col = ACCENT if i == 2 else SLATE
        _dot(ax, L + 1.4, yy, col, s=s)
        ax.text(L + 8.5, yy + 3.0, tag, family=SANS, fontsize=7.6, color=col, fontweight="bold", va="center")
        ax.text(L + 8.5, yy - 0.6, head, family=SERIF, fontsize=15, color=INK, fontweight="bold", va="center")
        ax.text(L + 8.5, yy - 5.2, body, family=SANS, fontsize=9.2, color=SECOND, va="center")
        yy -= 15.5

    _rule(ax, L, R, 16.0)
    ax.text(L, 11.5, "From a five-person team in Chile to a product other plants — and other countries — ask for.",
            family=SERIF, fontsize=11.5, color=INK, va="center")
    _foot(fig, "Advanced Analytics — Honeywell Chile · the long game")
    return fig


# =============================================================================
#  Content for the six per-dimension roadmaps (consumed by the build script)
# =============================================================================
LINES = [
    dict(eyebrow="Line 1 · Portfolio",
         title="Manage the project-products as one growing asset",
         aim="Treat the engine — not any single install — as the asset, and grow it deliberately.",
         phases=[("1–3 MONTHS", "Baseline the portfolio",
                  ["List the 3 Adaptive products: maturity & accounts", "Write a one-line 'product vs. project' test",
                   "Name the next candidate problem to solve"]),
                 ("3–6 MONTHS", "Add the next product",
                  ["Graduate one unsolved problem into a product", "Give each product a one-page product sheet",
                   "Track accounts and results per product"]),
                 ("6–12 MONTHS", "A managed portfolio",
                  ["Clear graduation criteria (project to product)", "A light portfolio review each quarter",
                   "Merge or retire the weak lines"])],
         results=["one page says what each product is", "a fourth line begins to take shape",
                  "the portfolio is curated, not accidental"],
         signal=("ON TRACK WHEN", "the team can say, on one page, what each product is, where it runs, and what's next.")),
    dict(eyebrow="Line 2 · Productize",
         title="Turn each install from a hand-build into a repeatable product",
         aim="Stop re-deriving per site; build the core once, reuse it everywhere.",
         phases=[("1–3 MONTHS", "Extract the reusable core",
                  ["Pull SAG core v1 out of the Andina install", "Write the levantamiento + commissioning checklist",
                   "Define the 'Lite' (fast, low-risk) scope"]),
                 ("3–6 MONTHS", "Prove reuse, cut the time",
                  ["Reuse the core at Los Colorados", "Build the URT / OT integration kit",
                   "Drive a full install toward ~3 months"]),
                 ("6–12 MONTHS", "Widen the product line",
                  ["Productize Adaptive Flotation the same way", "Version the core (v2) + a handover pack",
                   "A mixed team can install it without the core five"])],
         results=["the core exists as a versioned artefact", "a full install runs in ~3 months",
                  "two lines, installable by mixed teams"],
         signal=("ON TRACK WHEN", "a second site is installed mostly from the reusable core — not rebuilt from scratch.")),
    dict(eyebrow="Line 3 · Operating model",
         title="Split Build from Deploy, and install with mixed teams",
         aim="Protect time to build products; let more hands install them.",
         phases=[("1–3 MONTHS", "Name the two legs",
                  ["Mark Build vs Deploy on the calendar", "Protect a weekly slice of Build time",
                   "Brief APC / Simulation / Process leads"]),
                 ("3–6 MONTHS", "Prove the hand-off",
                  ["Run one install with an implementer leading", "Write a short implementer onboarding kit",
                   "Debrief and close the gaps"]),
                 ("6–12 MONTHS", "Deploy from spare capacity",
                  ["The area routinely staffs installs", "The core team shifts toward Build",
                   "Keep a simple capacity view current"])],
         results=["Build time is on the calendar, protected", "an install runs led by an implementer",
                  "scale stops depending on the core five"],
         signal=("ON TRACK WHEN", "an install runs well without a core-team member leading it.")),
    dict(eyebrow="Line 4 · Go-to-market",
         title="Convert the demand that already exists",
         aim="Make assessments, workshops and Sales convert into funded Adaptive work — don't chase new demand.",
         phases=[("1–3 MONTHS", "Arm the channels",
                  ["Ship the value-capture one-pager", "Build a demo kit per process",
                   "Brief the two KAMs on what we solve"]),
                 ("3–6 MONTHS", "Work the live channels",
                  ["Bring proof to the next Codelco workshop", "Turn assessment gaps into named steps",
                   "Land 1–2 'Lite' entries"]),
                 ("6–12 MONTHS", "A repeatable motion",
                  ["A land-and-expand playbook across accounts", "A shared pipeline view with Sales",
                   "Extend to the private field (Caserones)"])],
         results=["every channel has ready ammunition", "opportunities convert, not just surface",
                  "the motion repeats without heroics"],
         signal=("ON TRACK WHEN", "each assessment or workshop leaves with a costed Adaptive next step  (detailed next).")),
    dict(eyebrow="Line 5 · Frontier",
         title="Test the next bets without betting the team",
         aim="Extend the engine carefully — agentic tools and a corporate reconnect — bounded and measured.",
         phases=[("1–3 MONTHS", "Scope, don't sprawl",
                  ["Scope one agentic PoC on a real pain (MTTR)", "Map a working link to the dev team",
                   "Re-open contact with the Corporate Dev Center"]),
                 ("3–6 MONTHS", "Prove one thing",
                  ["Deliver the PoC; measure the MTTR effect", "Decide go / no-go honestly",
                   "A first small Smart APC collaboration item"]),
                 ("6–12 MONTHS", "Fold in what works",
                  ["Agentic becomes a standing, bounded line", "Sustained contribution to Smart APC",
                   "Keep every output interpretable"])],
         results=["one bet is scoped, not sprawling", "the PoC has a measured result",
                  "only what proved out is kept"],
         signal=("ON TRACK WHEN", "one frontier bet has a measured result — not just a demo.")),
    dict(eyebrow="Line 6 · Funding & cadence",
         title="Fund it inside projects, and keep it honest with one page",
         aim="No new budget on day one; make the work accountable and reviewed.",
         phases=[("1–3 MONTHS", "Stand up the rhythm",
                  ["Put every core / kit task on the tracker", "Bill each to a live install",
                   "Start the monthly review with Stjpe & Pablo"]),
                 ("3–6 MONTHS", "Show the return",
                  ["Show core-extraction cutting install effort", "Report the effect on delivery time & pipeline",
                   "Make the tracker the single source of truth"]),
                 ("6–12 MONTHS", "Earn the investment",
                  ["Use the evidence to earn a small Build allocation", "Fold quarterly value checks into the cadence",
                   "Budget earned, not asked"])],
         results=["work is tracked, not just intended", "the return is visible on one page",
                  "a protected slice of Build time is earned"],
         signal=("ON TRACK WHEN", "the monthly page is where drift surfaces and gets cleared early.")),
]


# =============================================================================
#  The plan on one page — the endgame first, so the detail never overwhelms
# =============================================================================
def v7_onepager(marker=None):
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "The plan on one page",
          "Where we stand, the move we're making, and where it ends up — before any detail",
          marker=marker)

    # 1 · where we stand
    ax.text(L, 78.0, "WHERE WE STAND", family=SANS, fontsize=7.2, color=MUTED, fontweight="bold", va="center")
    stats = [("3", "proven Adaptive products", "SAG · Flotation · Gains — one interpretable method"),
             ("2", "majors engaged", "BHP & Codelco · 4 sites live, 4+ in the pipeline"),
             ("1", "massive installed base", "Codelco already runs on our APC — a door wide open")]
    for (num, lab, sub), x in zip(stats, [L, 35.5, 66.5]):
        ax.text(x, 72.6, num, family=SERIF, fontsize=17, color=ACCENT, fontweight="bold", va="center")
        ax.text(x + 4.2, 73.4, lab, family=SANS, fontsize=8.6, color=INK, fontweight="bold", va="center")
        ax.text(x + 4.2, 70.2, sub, family=SANS, fontsize=7.0, color=SECOND, va="center")
    _rule(ax, L, R, 66.6)

    # 2 · the move
    ax.text(L, 62.8, "THE MOVE", family=SANS, fontsize=7.2, color=MUTED, fontweight="bold", va="center")
    ax.text(L + 14, 62.8, "from hand-built installs to a repeatable product", family=SERIF, fontsize=10.5, color=INK, va="center")
    ax.plot([L + 14, L + 48], [58.6, 58.6], color=SLATE_LT, lw=6, solid_capstyle="butt", zorder=3)
    ax.text(L + 50, 58.6, "today — ~9.4 person-months per install", family=SANS, fontsize=7.4, color=SECOND, va="center")
    ax.plot([L + 14, L + 14 + 34 * 0.6], [54.4, 54.4], color=SLATE, lw=6, solid_capstyle="butt", zorder=3)
    ax.text(L + 50, 54.4, "productized — ~5.6  ·  a −40% saving  ·  5 to 3 months", family=SANS, fontsize=7.4, color=SECOND, va="center")
    _rule(ax, L, R, 50.4)

    # 3 · six lines, four moves
    ax.text(L, 46.6, "HOW — SIX LINES, FOUR MOVES", family=SANS, fontsize=7.2, color=MUTED, fontweight="bold", va="center")
    names = ["Portfolio", "Productize", "Operating model", "Go-to-market", "Frontier", "Funding & cadence"]
    xs = [L, L + 15.2, L + 30.4, L + 45.6, L + 60.8, L + 76.0]
    for i, (nm, x) in enumerate(zip(names, xs)):
        n = i + 1
        ax.scatter([x + 1.0], [41.6], s=150, c=[LINE_COLORS[n]], edgecolors=[PAPER], linewidths=1.1, zorder=4)
        ax.text(x + 1.0, 41.55, str(n), family=SANS, fontsize=6.4, color="#ffffff", fontweight="bold",
                ha="center", va="center", zorder=5)
        ax.text(x + 3.2, 41.6, nm, family=SANS, fontsize=7.7, color=INK, fontweight="bold", va="center")
    for gname, gcol, gx0, gx1 in [("build & deliver", SLATE, L, L + 43.0), ("grow", GROW, L + 45.6, L + 58.0),
                                  ("explore", EXPLORE_C, L + 60.8, L + 72.5), ("sustain", SUSTAIN_C, L + 76.0, R)]:
        ax.plot([gx0, gx1], [37.8, 37.8], color=gcol, lw=1.6, solid_capstyle="butt")
        ax.text(gx0, 35.2, gname, family=SANS, fontsize=6.6, color=gcol, fontweight="bold", va="center")
    _rule(ax, L, R, 31.6)

    # 4 · the endgame
    ax.text(L, 27.8, "THE ENDGAME", family=SANS, fontsize=7.2, color=MUTED, fontweight="bold", va="center")
    ends = [("Adaptive by default", "every APC carries ML where it adds value", 60),
            ("Win analytics in Chile", "the reference the market measures against", 110),
            ("Export the engine", "the same playbook — new continents", 170)]
    for (t, sub, s), x in zip(ends, [L + 14, 45.5, 73.5]):
        _dot(ax, x, 23.0, SLATE if s < 170 else ACCENT, s=s)
        ax.text(x + 3.2, 23.0, t, family=SERIF, fontsize=9.8, color=INK, fontweight="bold", va="center")
        ax.text(x + 3.2, 19.6, sub, family=SANS, fontsize=6.9, color=SECOND, va="center")
    for cx in (41.5, 69.5):
        ax.text(cx, 23.0, "›", family=SANS, fontsize=11, color=MUTED, ha="center", va="center")

    _signal(ax, L, R, "FROM HERE",
            "everything that follows is the evidence and the detail — six lines, twelve months, one monthly page.")
    _foot(fig, "Advanced Analytics — Honeywell Chile · the whole plan, before the detail")
    return fig


# =============================================================================
#  The two arms — development & deployment, and the loop between them
# =============================================================================
def v7_two_arms(marker=None):
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "The team · two arms",
          "One team, two arms — one develops the products, one deploys them at scale",
          marker=marker)

    # divider, split to leave a window for the exchange arrows
    ax.plot([50, 50], [60.5, 74.0], color=HAIR, lw=0.8, zorder=1)
    ax.plot([50, 50], [27.0, 46.0], color=HAIR, lw=0.8, zorder=1)

    def arm(x0, tag, col, headline, lines, bench):
        _dot(ax, x0 + 0.8, 72.2, col, s=90)
        ax.text(x0 + 3.4, 72.0, tag, family=SANS, fontsize=9.2, color=col, fontweight="bold", va="center")
        ax.text(x0, 66.4, headline, family=SERIF, fontsize=12.5, color=INK, fontweight="bold", va="center")
        yy = 61.0
        for a in lines:
            ax.plot([x0, x0 + 1.4], [yy, yy], color=SLATE_LT, lw=1.7, solid_capstyle="butt")
            ax.text(x0 + 2.6, yy, a, family=SANS, fontsize=8.2, color=SECOND, va="center")
            yy -= 4.4
        ax.text(x0, 42.0, "THE BENCH", family=SANS, fontsize=6.6, color=MUTED, fontweight="bold", va="center")
        yy = 38.4
        for b in bench:
            ax.text(x0, yy, b, family=SANS, fontsize=7.4, color=SECOND, va="center")
            yy -= 3.6

    arm(L, "DEVELOPMENT", SLATE, "Invents and hardens the products",
        ["Turns hard plant problems into repeatable products",
         "Owns the reusable core, the kits, the release pace",
         "Carries the next bets — new processes, agentic"],
        ["Nicolás Grágeda — creative spearhead",
         "Louise Schmidt — software craft & productization",
         "Nicolás Neira — direction, roadmap, translation"])
    arm(54, "DEPLOYMENT", SUSTAIN_C, "Delivers and scales at the plant",
        ["Installs and commissions with mixed crews",
         "Alongside APC, Simulation and Process engineers",
         "Owns customer trust and the support handover"],
        ["José Rojas — senior delivery, customer lead",
         "Rafael Berrios — relentless, resourceful execution",
         "+ mixed-team implementers — e.g. Yesenia (Simulation)"])

    # the exchange, in the window between the columns
    ax.annotate("", xy=(56.0, 53.4), xytext=(43.5, 53.4),
                arrowprops=dict(arrowstyle="-|>", color=SLATE, lw=1.3))
    ax.text(48.0, 55.9, "products · kits · playbooks", family=SANS, fontsize=6.8, color=MUTED, ha="center", va="center")
    ax.annotate("", xy=(43.5, 48.6), xytext=(56.0, 48.6),
                arrowprops=dict(arrowstyle="-|>", color=SLATE, lw=1.3))
    ax.text(48.0, 46.2, "field lessons · new problems", family=SANS, fontsize=6.8, color=MUTED, ha="center", va="center")

    ax.text(50, 23.0, "The development arm builds it once — the deployment arm installs it everywhere.",
            family=SERIF, fontsize=9.8, color=SLATE, style="italic", ha="center", va="center")

    _signal(ax, L, R, "THE LOOP",
            "every install feeds field lessons back into development — the engine improves with each one.")
    _foot(fig, "Advanced Analytics — Honeywell Chile · roles reflect strengths, not a formal org chart")
    return fig


# =============================================================================
#  The installed base — Codelco already runs on our APC
# =============================================================================
def v7_installed_base(marker=None):
    fig, ax = _wide(); L, R = 4.5, 95.5
    _head(fig, "The golden opportunity",
          "Codelco already runs on our APC — an installed base waiting for its Adaptive layer",
          marker=marker)

    # left: the statement + footprint
    ax.text(L, 73.0, "THE BASE", family=SANS, fontsize=7.6, color=ACCENT, fontweight="bold", va="center")
    for j, ln in enumerate(["Years of APC delivery left us embedded", "across Codelco's divisions — control", "rooms that already run our controllers."]):
        ax.text(L, 68.0 - j * 3.6, ln, family=SERIF, fontsize=11, color=INK, va="center")
    filled = {(0, 1), (1, 4), (2, 2), (3, 6)}
    for r in range(4):
        for c in range(9):
            x = L + 1.0 + c * 3.6; y = 52.5 - r * 3.9
            if (r, c) in filled:
                ax.scatter([x], [y], s=68, c=[SLATE], edgecolors=[PAPER], linewidths=1.0, zorder=4)
            else:
                ax.scatter([x], [y], s=54, c=[PAPER], edgecolors=[SLATE_LT], linewidths=1.0, zorder=3)
    ax.text(L, 34.4, "illustrative — the APC footprint across divisions;", family=SANS, fontsize=6.9, color=MUTED, style="italic", va="center")
    ax.text(L, 31.8, "filled = already carrying an Adaptive layer today", family=SANS, fontsize=6.9, color=MUTED, style="italic", va="center")

    ax.plot([46, 46], [26, 74], color=HAIR, lw=0.8, zorder=1)

    # right: the capitalization
    RX = 50
    ax.text(RX, 73.0, "HOW WE CAPITALIZE — ASSERTIVELY", family=SANS, fontsize=7.6, color=ACCENT, fontweight="bold", va="center")
    plays = [
        ("Attach", ["every controller in the base is a candidate for the", "Adaptive layer — no new platform, no new vendor"]),
        ("Ride", ["every APC upgrade or expansion carries Adaptive", "from day one — the default, not an add-on"]),
        ("Open doors", ["division workshops — DET, DAND, with Casa Matriz —", "are already putting us in the room"]),
    ]
    yy = 66.5
    for t, lines in plays:
        _dot(ax, RX + 0.8, yy, SLATE, s=70)
        ax.text(RX + 3.4, yy, t, family=SERIF, fontsize=11.5, color=INK, fontweight="bold", va="center")
        for j, ln in enumerate(lines):
            ax.text(RX + 3.4, yy - 4.0 - j * 3.0, ln, family=SANS, fontsize=7.9, color=SECOND, va="center")
        yy -= 13.5

    _signal(ax, L, R, "THE POINT",
            "the fastest market to win is the one already running our controllers — the six lines are how we take it.")
    _foot(fig, "Advanced Analytics — Honeywell Chile · footprint illustrative; the base was built over years of APC delivery")
    return fig
