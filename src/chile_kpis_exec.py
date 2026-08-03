"""Exec-deck-only exhibit builders (the Pablo Campos cut).

Three redesigned exhibits plus the reworked closing, all on the editorial
design system from chile_kpis_helpers. Wide 16:9 canvases (12.8 x 6.55).
"""
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch
from chile_kpis_helpers import (INK, SECOND, MUTED, HAIR, PAPER, ACCENT, SLATE,
                                SLATE_LT, SERIF, SANS, _masthead)


def _canvas():
    fig = plt.figure(figsize=(12.8, 6.55))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
    return fig, ax


def _node(ax, x0, y0, w, h, face, edge=HAIR, lw=0.8):
    ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0,rounding_size=1.4",
                 facecolor=face, edgecolor=edge, lw=lw, zorder=3, mutation_aspect=0.6))


def _strip(ax, face, edge, bar, label, label_col, head, support):
    """Bottom takeaway strip (same idiom as the report's closing strips)."""
    _node(ax, 9, 6.5, 82, 13.5, face, edge=edge, lw=0.9)
    ax.plot([11, 11], [8.3, 18.2], color=bar, lw=2.4, solid_capstyle="butt", zorder=4)
    ax.text(13, 17.2, label, family=SANS, fontsize=8, color=label_col, fontweight="bold", va="center")
    ax.text(13, 13.9, head, family=SERIF, fontsize=10.5, color=INK, va="center")
    for j, line in enumerate(support):
        ax.text(13, 10.8 - j * 2.5, line, family=SANS, fontsize=7.8, color=SECOND,
                style="italic", va="center")


# =============================================================================
#  Slide 11 — Our position: installed base + running tier-1 analytics
# =============================================================================
def hw_position():
    fig, ax = _canvas()
    L, R = 5.5, 94.5
    _masthead(fig, "DEEP DIVE · OUR POSITION", "The high ground is already ours",
              "installed base and running analytics in tier-1 plants — the record just isn't public yet",
              x0=0.035, hl_in=0.60)

    # band 1 — the installed base
    ax.text(L, 85.5, "THE INSTALLED BASE — WHAT A CHALLENGER WOULD HAVE TO BUILD",
            family=SANS, fontsize=8, color=ACCENT, fontweight="bold", va="center")
    stats = [
        (">30%", ["of world copper output runs", "on Honeywell technology [1]"]),
        ("100+",  ["mining & metals sites on", "its control systems [2]"]),
        ("20 yrs", ["Honeywell–Codelco automation", "joint venture, est. 2006 [3]"]),
    ]
    for (val, caps), x in zip(stats, [L, 24.5, 43]):
        ax.text(x, 79.8, val, family=SERIF, fontsize=16, color=INK, va="center")
        for j, cap in enumerate(caps):
            ax.text(x, 75.9 - j * 2.3, cap, family=SANS, fontsize=7.3, color=SECOND, va="center")

    # right — the 30% drawn as a proportion track
    bx0, bx1, by = 64, R, 77.2
    ax.text(bx0, 81.6, "SHARE OF WORLD COPPER OUTPUT ON HONEYWELL CONTROLS [1]",
            family=SANS, fontsize=6.8, color=MUTED, fontweight="bold", va="center")
    ax.add_patch(Rectangle((bx0, by - 1.5), bx1 - bx0, 3.0, facecolor=HAIR, edgecolor="none"))
    ax.add_patch(Rectangle((bx0, by - 1.5), (bx1 - bx0) * 0.30, 3.0, facecolor=ACCENT, edgecolor="none"))
    ax.text(bx0, 72.6, "Honeywell  >30%", family=SANS, fontsize=7.2, color=INK,
            fontweight="bold", va="center")
    ax.text(bx1, 72.6, "everyone else", family=SANS, fontsize=7.2, color=MUTED,
            va="center", ha="right")

    ax.plot([L, R], [68.6, 68.6], color=HAIR, lw=0.8)

    # band 2 — running analytics in tier-1 plants
    ax.text(L, 64.8, "THE PROOF — ADAPTIVE ANALYTICS IN TIER-1 PLANTS [4]",
            family=SANS, fontsize=8, color=ACCENT, fontweight="bold", va="center")
    ax.text(L, 61.9, "Adaptive SAG APC — +1–2% throughput above standard APC · flotation and gains variants following",
            family=SANS, fontsize=7.4, color=SECOND, style="italic", va="center")

    base_y = 47.0
    ax.plot([9, 91], [base_y, base_y], color=HAIR, lw=1.0, zorder=2)
    stations = [
        ("Escondida",   "BHP",          "running · 3 SAG mills",   "run"),
        ("Andina",      "Codelco",      "landing · in contract",   "motion"),
        ("Los Pelambres","Antofagasta", "pilot under way",         "motion"),
        ("Collahuasi",  "Glencore",     "proposal presented",      "pipe"),
        ("El Teniente", "Codelco",      "under evaluation",        "pipe"),
    ]
    xs = [14, 31.5, 49, 66.5, 84]
    for (site, op, status, kind), x in zip(stations, xs):
        if kind == "run":
            ax.scatter([x], [base_y], s=200, color=ACCENT, zorder=4)
        elif kind == "motion":
            ax.scatter([x], [base_y], s=200, facecolor=PAPER, edgecolor=SLATE, linewidth=1.8, zorder=4)
        else:
            ax.scatter([x], [base_y], s=200, facecolor=PAPER, edgecolor=MUTED, linewidth=1.2, zorder=4)
        ax.text(x, 54.6, site, family=SERIF, fontsize=10, color=INK, fontweight="bold",
                ha="center", va="center")
        ax.text(x, 51.8, op, family=SANS, fontsize=7.2, color=MUTED, ha="center", va="center")
        ax.text(x, 42.2, status, family=SANS, fontsize=7.2, color=SECOND, ha="center", va="center")

    groups = [("RUNNING", 10, 18.5), ("IN MOTION", 27, 53.5), ("PIPELINE", 62, 88.5)]
    for glabel, gx0, gx1 in groups:
        ax.plot([gx0, gx1], [38.2, 38.2], color=SECOND, lw=0.9, solid_capstyle="butt")
        ax.text((gx0 + gx1) / 2, 35.6, glabel, family=SANS, fontsize=7, color=MUTED,
                fontweight="bold", ha="center", va="center")

    # window strip
    _strip(ax, "#f7ecec", "#e6c9c9", ACCENT, "THE WINDOW — OPEN, BUT MOVING", ACCENT,
           "Every asset is in place; the public record is being written this capex cycle.",
           ["Microsoft arrived at Escondida in March 2026; Anglo American builds in-house at Los Bronces.",
            "The first visible flagship reference will define the category — nothing stops it from being ours."])

    fig.text(0.965, 0.016,
             "[1][2] Honeywell corporate materials, mining & metals (vendor-reported)  ·  "
             "[3] Honeywell–Codelco automation JV (est. 2006)  ·  [4] internal deployment record, 2023–26",
             family=SANS, fontsize=6.6, color=MUTED, ha="right")
    return fig


# =============================================================================
#  Slide 12 — Market context: where the niche sits, and where it is heading
# =============================================================================
def market_context():
    fig, ax = _canvas()
    L, R = 5.5, 94.5
    _masthead(fig, "DEEP DIVE · MARKET CONTEXT", "Small on paper, concentrated in practice — and growing",
              "what analysts measure, the niche inside it, and where that niche is heading",
              x0=0.035, hl_in=0.60)

    # left — the narrowing path
    ax.text(L, 85.5, "WHERE IT SITS — FROM BROAD CATEGORIES TO THE NICHE",
            family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")
    tiles = [
        ("Mining software (broad)",            "$12.3B", "fleet · planning · compliance — analytics is only a subset", False),
        ("Digital mining (broad)",             "$8.5B",  "IoT, connectivity, data platforms — never isolated", False),
        ("Mineral-processing solutions",       "$91M",   "software + services — the narrowest measured category", False),
        ("Concentrator analytics",             "$45–55M","the slice that decides mining's cost battle — our terrain", True),
    ]
    y0s = [68.5, 54.5, 40.5, 24.0]
    hts = [11.0, 11.0, 11.0, 13.0]
    for (name, val, note, hot), y0, h in zip(tiles, y0s, hts):
        face = ACCENT if hot else "#f3f1ec"
        edge = ACCENT if hot else HAIR
        tcol = "#ffffff" if hot else INK
        scol = "#f2d7d7" if hot else SECOND
        _node(ax, L, y0, 46.5, h, face, edge=edge, lw=0.9)
        ax.text(L + 2.2, y0 + h - 3.2, name, family=SERIF, fontsize=10 if not hot else 11,
                color=tcol, fontweight="bold", va="center")
        ax.text(L + 2.2, y0 + 2.9, note, family=SANS, fontsize=6.9, color=scol, va="center")
        ax.text(L + 44.3, y0 + h - 3.4, val, family=SERIF, fontsize=13 if not hot else 15,
                color=tcol, va="center", ha="right")
        if y0 != y0s[-1]:
            nx = L + 23
            ax.plot([nx, nx], [y0 - 0.4, y0 - 2.7], color=MUTED, lw=1.0, zorder=2)
            ax.scatter([nx], [y0 - 2.9], marker="v", s=28, color=MUTED, zorder=3)

    # right — the growth read
    ax.plot([56.5, 56.5], [22, 84], color=HAIR, lw=0.8)
    gx = 60.5
    ax.text(gx, 85.5, "WHERE IT GOES — TODAY TO 2034", family=SANS, fontsize=8,
            color=MUTED, fontweight="bold", va="center")

    def yv(v):                      # $M -> axis y  (40..95 $M mapped to 36..70)
        return 36 + (v - 40) * (70 - 36) / (95 - 40)
    x24, x34 = 66.5, 87.5
    # 2024 range capsule
    ax.add_patch(FancyBboxPatch((x24 - 1.4, yv(45)), 2.8, yv(55) - yv(45),
                 boxstyle="round,pad=0,rounding_size=0.9", facecolor=SLATE,
                 edgecolor="none", mutation_aspect=0.6, zorder=4))
    ax.add_patch(FancyBboxPatch((x34 - 1.4, yv(65)), 2.8, yv(90) - yv(65),
                 boxstyle="round,pad=0,rounding_size=0.9", facecolor=ACCENT,
                 edgecolor="none", mutation_aspect=0.6, zorder=4))
    ax.plot([x24 + 1.6, x34 - 1.6], [yv(50), yv(77.5)], color=SLATE_LT, lw=1.2, zorder=3)
    ax.text((x24 + x34) / 2, (yv(50) + yv(77.5)) / 2 + 4.4, "+5–8% a year",
            family=SERIF, fontsize=10.5, color=INK, ha="center", va="center")
    ax.text(x24, yv(55) + 3.2, "$45–55M", family=SERIF, fontsize=11.5, color=INK,
            ha="center", va="center")
    ax.text(x34, yv(90) + 3.2, "$65–90M", family=SERIF, fontsize=11.5, color=INK,
            ha="center", va="center")
    ax.text(x24, 34.0, "TODAY · 2024", family=SANS, fontsize=7, color=MUTED,
            fontweight="bold", ha="center", va="center")
    ax.text(x34, 34.0, "2034E", family=SANS, fontsize=7, color=MUTED,
            fontweight="bold", ha="center", va="center")

    ax.text(gx, 30.0, "WHAT PULLS IT UP", family=SANS, fontsize=7.2, color=MUTED,
            fontweight="bold", va="center")
    pulls = [
        "the margin crisis turns optimisation into survival spend",
        "81% of the \\$104.5B capex pipeline lands on existing plants",
        "challengers entering — demand validated, category still open",
    ]
    for j, line in enumerate(pulls):
        yy = 27.2 - j * 2.6
        ax.add_patch(Rectangle((gx, yy - 0.25), 1.1, 0.5, facecolor=SLATE_LT, edgecolor="none"))
        ax.text(gx + 2.2, yy, line, family=SANS, fontsize=7.4, color=SECOND, va="center")

    _strip(ax, "#eef0f0", SLATE_LT, SLATE, "THE READ", SLATE,
           "Small enough for one committed player to lead — and it sits inside budgets our customers already spend.",
           ["Derived estimate: 50–60% of mineral-processing solutions (\\$91M, 2024) attributed to concentrators — indicative, not settled."])

    fig.text(0.965, 0.016,
             "Sources: Global Growth Insights · SNS/M&M/Metastat · MRF/Precedence · Valyu Deep Research estimates",
             family=SANS, fontsize=6.8, color=MUTED, ha="right")
    return fig


# =============================================================================
#  Slide 13 — Sizing method: how the $45–90M figure is built
# =============================================================================
def sizing_method():
    fig, ax = _canvas()
    L, R = 5.5, 94.5
    _masthead(fig, "DEEP DIVE · MARKET CONTEXT", "Where the \\$45–90M comes from",
              "three steps from the narrowest measured category to the concentrator niche",
              x0=0.035, hl_in=0.60)

    # ---- left: the derivation drawn to scale --------------------------------
    ax.text(L, 85.5, "THE ARITHMETIC — DRAWN TO SCALE, \\$M", family=SANS, fontsize=8,
            color=MUTED, fontweight="bold", va="center")

    BASE = 30.0
    yv = lambda v: BASE + v * 0.50          # $M -> axis y  (95M spans ~47 units)
    cols = [14, 31, 46]
    bw = 7.0

    ax.plot([9, 51], [BASE, BASE], color=HAIR, lw=1.0)

    # step 1 — the measured category (full bar 0 -> 91.33)
    ax.add_patch(FancyBboxPatch((cols[0] - bw/2, BASE), bw, yv(91.33) - BASE,
                 boxstyle="round,pad=0,rounding_size=0.9", facecolor=SLATE_LT,
                 edgecolor="none", mutation_aspect=0.6, zorder=3))
    ax.text(cols[0], yv(91.33) + 3.0, "$91.33M", family=SERIF, fontsize=11.5,
            color=INK, ha="center", va="center")
    ax.text(cols[0], 26.8, "Mineral-processing", family=SANS, fontsize=7.2, color=SECOND,
            ha="center", va="center")
    ax.text(cols[0], 24.4, "solutions · 2024 [19]", family=SANS, fontsize=7.2, color=SECOND,
            ha="center", va="center")

    # step 2 — the concentrator share (range 45-55)
    ax.add_patch(FancyBboxPatch((cols[1] - bw/2, yv(45)), bw, yv(55) - yv(45),
                 boxstyle="round,pad=0,rounding_size=0.9", facecolor=SLATE,
                 edgecolor="none", mutation_aspect=0.6, zorder=3))
    ax.plot([cols[1], cols[1]], [BASE, yv(45)], color=HAIR, lw=0.8, zorder=2)
    ax.text(cols[1], yv(55) + 3.0, "$45–55M", family=SERIF, fontsize=11.5,
            color=INK, ha="center", va="center")
    ax.text(cols[1], 26.8, "Concentrator", family=SANS, fontsize=7.2, color=SECOND,
            ha="center", va="center")
    ax.text(cols[1], 24.4, "analytics · today", family=SANS, fontsize=7.2, color=SECOND,
            ha="center", va="center")

    # step 3 — the projection (range 65-90)
    ax.add_patch(FancyBboxPatch((cols[2] - bw/2, yv(65)), bw, yv(90) - yv(65),
                 boxstyle="round,pad=0,rounding_size=0.9", facecolor=ACCENT,
                 edgecolor="none", mutation_aspect=0.6, zorder=3))
    ax.plot([cols[2], cols[2]], [BASE, yv(65)], color=HAIR, lw=0.8, zorder=2)
    ax.text(cols[2], yv(90) + 3.0, "$65–90M", family=SERIF, fontsize=11.5,
            color=INK, ha="center", va="center")
    ax.text(cols[2], 26.8, "Concentrator", family=SANS, fontsize=7.2, color=SECOND,
            ha="center", va="center")
    ax.text(cols[2], 24.4, "analytics · 2034E", family=SANS, fontsize=7.2, color=SECOND,
            ha="center", va="center")

    # the two operations between the columns
    for xm, op, cap1, cap2, xa0, xa1 in [
        (22.5, "× 50–60%", "share attributed", "to concentrators", 18.2, 26.8),
        (38.5, "+5–8% a year", "ten conservative", "years", 35.2, 41.8),
    ]:
        ax.text(xm, 49.0, op, family=SERIF, fontsize=10.5, color=INK,
                fontweight="bold", ha="center", va="center")
        ax.text(xm, 45.6, cap1, family=SANS, fontsize=6.8, color=MUTED, ha="center", va="center")
        ax.text(xm, 43.4, cap2, family=SANS, fontsize=6.8, color=MUTED, ha="center", va="center")
        ax.annotate("", xy=(xa1, 39.5), xytext=(xa0, 39.5),
                    arrowprops=dict(arrowstyle="->", color=MUTED, lw=1.1))

    # ---- right: why the assumptions hold ------------------------------------
    gx = 57.5
    ax.plot([54.5, 54.5], [22, 84], color=HAIR, lw=0.8)
    ax.text(gx, 85.5, "WHY THESE ASSUMPTIONS HOLD", family=SANS, fontsize=8,
            color=MUTED, fontweight="bold", va="center")
    steps = [
        ("01", "The starting point is measured",
         ["\\$91.33M is the narrowest category any analyst reports —",
          "mineral-processing software + services, 2024 [19]."]),
        ("02", "The share is anchored on volume",
         ["Concentrators carry ≈50–60% of mineral-processing",
          "activity, based on copper's weight in processed tonnage."]),
        ("03", "The growth is conservative",
         ["5–8% a year, against 7–12% for the umbrella categories —",
          "and 81% of the capex wave lands on exactly these plants."]),
    ]
    y = 80.5
    for num, head, lines in steps:
        ax.text(gx, y, num, family=SERIF, fontsize=11, color=SLATE_LT,
                fontweight="bold", va="center")
        ax.text(gx + 4.5, y, head, family=SERIF, fontsize=10, color=INK,
                fontweight="bold", va="center")
        for j, line in enumerate(lines):
            ax.text(gx + 4.5, y - 3.0 - j * 2.4, line, family=SANS, fontsize=7.3,
                    color=SECOND, va="center")
        y -= 10.8
    ax.plot([gx, R], [47.5, 47.5], color=HAIR, lw=0.8)
    ax.text(gx, 44.4, "CROSS-CHECK — THE FIELD AGREES", family=SANS, fontsize=7.2,
            color=ACCENT, fontweight="bold", va="center")
    for j, line in enumerate([
        "The visible leaders (Imubit, Seeq) each likely book \\$10–50M a year;",
        "no vendor reports concentrator revenue beyond that range.",
        "The arithmetic and the field point to the same order of magnitude.",
    ]):
        ax.text(gx, 41.2 - j * 2.5, line, family=SANS, fontsize=7.3, color=SECOND, va="center")

    _strip(ax, "#eef0f0", SLATE_LT, SLATE, "THE HONEST LABEL", SLATE,
           "A derived estimate, not an analyst-reported segment — shown step by step so it can be challenged.",
           ["If any assumption moves, the market stays a niche in the tens of millions — the strategic read does not change."])

    fig.text(0.965, 0.016,
             "[19] Global Growth Insights, Mineral Processing Solutions Market (2024) · share & growth: Valyu Deep Research estimates · cross-check: vendor disclosures",
             family=SANS, fontsize=6.6, color=MUTED, ha="right")
    return fig


# =============================================================================
#  Slide 14 — The real moat, as a time-to-replicate ladder
# =============================================================================
def moat_ladder():
    fig, ax = _canvas()
    L, R = 5.5, 94.5
    _masthead(fig, "DEEP DIVE · THE REAL MOAT", "What defends this market is time, not technology",
              "each defense, measured by how long a rival needs to copy it",
              x0=0.035, hl_in=0.60)

    AX0, AX1 = 36, 92.5            # chart x-range
    zones = [("MONTHS", AX0, 56), ("YEARS", 56, 77), ("DECADES", 77, AX1)]
    for zlabel, zx0, zx1 in zones:
        ax.text((zx0 + zx1) / 2, 83.4, zlabel, family=SANS, fontsize=7.5, color=MUTED,
                fontweight="bold", ha="center", va="center")
    for zx in (56, 77):
        ax.plot([zx, zx], [27, 81], color=HAIR, lw=0.8, zorder=1)

    rows = [
        ("Technology",           "algorithms, features, dashboards",              45,  False,
         "copied in months — table stakes, not a moat"),
        ("Integration depth",    "wired into the legacy DCS, site by site",       57,  True,
         "6–12 months per plant"),
        ("Domain expertise",     "flotation & comminution chemistry",             66,  True,
         "years — earned ore body by ore body"),
        ("Operational trust",    "switching means retraining & downtime risk",    72,  True,
         "years — compounds with tenure"),
        ("Partnership networks", "channels and joint ventures",                   87,  True,
         "decades — the 20-yr Codelco JV lives here"),
    ]
    ys = [76.5, 66.5, 56.5, 46.5, 36.5]
    for (title, note, dotx, held, time_note), y in zip(rows, ys):
        ax.text(L, y + 1.4, title, family=SERIF, fontsize=10.5, color=INK,
                fontweight="bold", va="center")
        ax.text(L, y - 1.6, note, family=SANS, fontsize=7.2, color=SECOND, va="center")
        ax.plot([AX0, dotx - 1.2], [y, y], color=HAIR, lw=1.2, zorder=2)
        if held:
            ax.scatter([dotx], [y], s=150, color=ACCENT, zorder=4)
        else:
            ax.scatter([dotx], [y], s=150, facecolor=PAPER, edgecolor=MUTED, linewidth=1.4, zorder=4)
        if dotx > 78:
            ax.text(dotx - 2.6, y + 2.6, time_note, family=SANS, fontsize=7, color=MUTED,
                    ha="right", va="center")
        else:
            ax.text(dotx + 2.6, y + 2.6, time_note, family=SANS, fontsize=7, color=MUTED,
                    ha="left", va="center")

    # legend
    ax.scatter([AX0 + 1], [28.0], s=90, color=ACCENT, zorder=4)
    ax.text(AX0 + 3.2, 28.0, "already held by Honeywell", family=SANS, fontsize=7.2,
            color=SECOND, va="center")
    ax.scatter([AX0 + 24], [28.0], s=90, facecolor=PAPER, edgecolor=MUTED, linewidth=1.4, zorder=4)
    ax.text(AX0 + 26.2, 28.0, "available to anyone", family=SANS, fontsize=7.2,
            color=SECOND, va="center")

    _strip(ax, "#eef0f0", SLATE_LT, SLATE, "THE READ", SLATE,
           "Depth beats brilliance — the layers that decide this market are already dug.",
           ["Technology is copied in months; trust and channels take decades — a new rival starts twenty years behind.",
            "Majors can always build in-house (Anglo's IROC): the market to defend is the plants that buy, not build."])

    fig.text(0.965, 0.016,
             "Source: Valyu Deep Research, section V — replication-time ordering is this report's reading",
             family=SANS, fontsize=6.8, color=MUTED, ha="right")
    return fig


# =============================================================================
#  Slide 15 — closing: three things to take from this market
# =============================================================================
def closing_reads():
    fig, ax = _canvas()
    L, R = 5.5, 94.5
    _masthead(fig, "CONCLUSIONS · THE READ", "Three things to take from this market",
              "the market, the pressure, the position — and what they add up to",
              x0=0.035, hl_in=0.62)

    ax.text(L, 88.3, "THREE READS", family=SANS, fontsize=8, color=MUTED,
            fontweight="bold", va="center")

    recs = [
        ("1", "A real market, hiding inside broad categories",
         ["Concentrator analytics: \\$45–55M today, \\$65–90M by 2034 — a niche, but a definable one",
          "Half the global opportunity sits in Chile and Peru — plants we already serve, on our home court",
          "It lives inside categories customers already buy: control, optimisation and process software"],
         "45–55%", ["of the global opportunity", "sits in one country"]),
        ("2", "Structural pressure is creating the budget",
         ["Chile's cost advantage is eroding — 17% in 2021 toward ~4% by 2030 — and it is not cyclical",
          "The response is brownfield: 81% of \\$104.5B in capex aims at existing plants",
          "That capex buys throughput, recovery and energy efficiency — exactly what analytics delivers"],
         "81%", ["of the capex pipeline", "lands on existing plants"]),
        ("3", "The position is ours; the leadership isn't yet",
         ["Installed base, a 20-year Codelco venture and analytics running in tier-1 plants put us inside",
          "Challengers are arriving (Microsoft at Escondida) and majors build in-house (Anglo's IROC)",
          "What's missing is a public flagship reference — visible proof that defines the category"],
         "20 yrs", ["of Codelco partnership,", "plus running references"]),
    ]
    tops = [84, 63, 42]
    for (num, title, bullets, aval, acaps), top in zip(recs, tops):
        ax.text(8, top - 6.0, num, family=SERIF, fontsize=30, color=SLATE_LT,
                fontweight="bold", ha="center", va="center")
        ax.text(15, top - 2.5, title, family=SERIF, fontsize=11.5, color=INK,
                fontweight="bold", va="center")
        for j, line in enumerate(bullets):
            yy = top - 6.6 - j * 2.9
            ax.add_patch(Rectangle((15, yy - 0.25), 1.1, 0.5, facecolor=SLATE_LT,
                                   edgecolor="none", zorder=3))
            ax.text(17.3, yy, line, family=SANS, fontsize=7.8, color=SECOND, va="center")
        ax.text(R, top - 4.2, aval, family=SERIF, fontsize=16, color=INK, va="center", ha="right")
        for j, cap in enumerate(acaps):
            ax.text(R, top - 8.0 - j * 2.3, cap, family=SANS, fontsize=7.2, color=MUTED,
                    va="center", ha="right")
        if top != tops[-1]:
            ax.plot([L, R], [top - 17.6, top - 17.6], color=HAIR, lw=0.8)

    _strip(ax, "#f7ecec", "#e6c9c9", ACCENT, "THE BOTTOM LINE", ACCENT,
           "The market is being decided this capex cycle — our position converts only if we make it visible.",
           ["A flagship reference, told publicly, would turn two decades of installed trust into category leadership."])

    fig.text(0.965, 0.016,
             "Synthesis of sections II–V · figures as cited on the underlying exhibits",
             family=SANS, fontsize=6.8, color=MUTED, ha="right")
    return fig
