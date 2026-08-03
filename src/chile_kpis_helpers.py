"""Chile KPIs — editorial design system and figure builders.

Everything that defines the report's *look* and every chart function lives here,
so the notebook stays data + narrative. Import with:

    from chile_kpis_helpers import *      # palette + all builders
    apply_theme()

Then call the builders (kpi_band, export_cascade, trade_overview,
gdp_partition, mining_deepdive, concentrator_dumbbell) with your data.
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import font_manager, gridspec
from matplotlib.patches import Rectangle, Polygon, FancyBboxPatch, Circle

# ---- Palette (restrained editorial / newspaper) -----------------------------
INK      = "#1a1a18"  # primary ink   — headlines, hero numbers, totals
SECOND   = "#55534d"  # secondary ink — captions, sub-labels
MUTED    = "#8a877f"  # muted         — tile labels, axis text, sources
HAIR     = "#d8d4c9"  # hairline      — rules, gridlines, tile dividers
PAPER    = "#fbfaf7"  # surface       — warm off-white page
ACCENT   = "#b2182b"  # deep red      — masthead rule, section ticks, the one highlighted mark
SLATE    = "#41606e"  # data hue      — calm steel-blue for single-series bars/lines
SLATE_LT = "#9db2ba"  # light data    — secondary/outflow bars, unfilled tracks

# ---- Type -------------------------------------------------------------------
_fonts = {f.name for f in font_manager.fontManager.ttflist}
SERIF = next((f for f in ("Georgia", "Charter", "Palatino", "DejaVu Serif") if f in _fonts), "serif")
SANS  = next((f for f in ("Helvetica Neue", "Arial", "DejaVu Sans") if f in _fonts), "sans-serif")


def apply_theme():
    """Apply the editorial matplotlib defaults. Call once per session."""
    plt.rcParams.update({
        "figure.facecolor":  PAPER,
        "axes.facecolor":    PAPER,
        "savefig.facecolor": PAPER,
        "figure.dpi":        150,
        "savefig.dpi":       200,
        "font.family":       SANS,
        "text.color":        INK,
        "axes.edgecolor":    HAIR,
        "axes.labelcolor":   SECOND,
        "axes.titlecolor":   INK,
        "xtick.color":       MUTED,
        "ytick.color":       MUTED,
        "axes.grid":         True,
        "grid.color":        HAIR,
        "grid.linewidth":    0.8,
        "axes.spines.top":   False,
        "axes.spines.right": False,
        "axes.spines.left":  False,
    })


def _ink_on(hexcol):
    """White or ink text, whichever reads on the given fill colour."""
    r, g, b = (int(hexcol[i:i+2], 16) / 255 for i in (1, 3, 5))
    return "#ffffff" if (0.2126*r + 0.7152*g + 0.0722*b) < 0.55 else INK


def _masthead(fig, kicker, headline, subtitle=None, x0=0.055, x1=0.965, lw=2.4, hl_in=0.70):
    """Editorial masthead with a consistent top margin and line-to-title gap.

    Vertical positions are fixed in *inches from the top* so every figure's header
    reads identically no matter its overall height (rule 0.14in down, CHILE
    baseline 0.44in, headline 0.70in). This is the single source of the header
    padding — never hand-place the rule/CHILE per figure."""
    H, W = fig.get_figheight(), fig.get_figwidth()
    yf = lambda inch: 1 - inch / H
    fig.add_artist(plt.Line2D([x0, x1], [yf(0.14), yf(0.14)], color=ACCENT, lw=lw,
                              transform=fig.transFigure, clip_on=False))
    fig.text(x0, yf(0.44), "CHILE", family=SERIF, fontsize=17, color=INK, fontweight="bold", va="baseline")
    fig.text(x0 + 0.86 / W + 0.012, yf(0.35), kicker, family=SANS, fontsize=9.5,
             color=ACCENT, fontweight="bold", va="center")
    fig.text(x0, yf(hl_in), headline, family=SERIF, fontsize=13, color=INK, va="baseline")
    if subtitle:
        fig.text(x1, yf(hl_in), subtitle, family=SERIF, fontsize=9.3, color=SECOND,
                 style="italic", va="baseline", ha="right")


# =============================================================================
#  1 · KPI stat-tile header band
# =============================================================================
def kpi_band(title, kicker, subtitle, groups, source="Source: illustrative figures"):
    """Render an editorial stat-tile header band.

    groups : list of (band_label, tiles) where tiles is a list of
             (label, value, caption). Bands stack vertically; tiles fill a row.
    """
    n_bands = len(groups)
    HEAD_IN, BAND_IN, FOOT_IN = 1.00, 1.55, 0.55
    fig_h = HEAD_IN + BAND_IN * n_bands + FOOT_IN

    fig = plt.figure(figsize=(9.2, fig_h))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    L, R = 0.055, 0.945
    yf = lambda inches_from_top: 1 - inches_from_top / fig_h

    ax.plot([L, R], [yf(0.22), yf(0.22)], color=ACCENT, lw=2.4, solid_capstyle="butt")
    ax.plot([L, R], [yf(0.27), yf(0.27)], color=INK,    lw=0.8, solid_capstyle="butt")

    fig.text(L, yf(0.60), title, family=SERIF, fontsize=25, color=INK, weight="bold", va="center")
    fig.text(L + 0.155, yf(0.585), kicker, family=SANS, fontsize=11, color=ACCENT, weight="bold", va="center")
    fig.text(R, yf(0.585), subtitle, family=SERIF, fontsize=9.5, color=SECOND, style="italic", va="center", ha="right")

    for b, (band_label, tiles) in enumerate(groups):
        band_top = HEAD_IN + b * BAND_IN
        if b > 0:
            ax.plot([L, R], [yf(band_top - 0.05), yf(band_top - 0.05)], color=HAIR, lw=0.8)
        fig.text(L, yf(band_top + 0.18), band_label.upper(), family=SANS, fontsize=8,
                 color=MUTED, weight="bold", va="center")
        ax.plot([L, L + 0.02], [yf(band_top + 0.30), yf(band_top + 0.30)],
                color=ACCENT, lw=2, solid_capstyle="butt")

        cellw = (R - L) / len(tiles)
        for i, (label, value, cap) in enumerate(tiles):
            x0, xc = L + i * cellw, L + i * cellw + 0.022
            if i > 0:
                ax.plot([x0, x0], [yf(band_top + BAND_IN - 0.20), yf(band_top + 0.42)], color=HAIR, lw=0.8)
            fig.text(xc, yf(band_top + 0.55), label.upper(), family=SANS, fontsize=8.5,
                     color=MUTED, weight="bold", va="center")
            fig.text(xc, yf(band_top + 0.95), value, family=SERIF, fontsize=26, color=INK, va="center")
            fig.text(xc, yf(band_top + 1.30), cap, family=SANS, fontsize=8, color=SECOND, style="italic", va="center")

    ax.plot([L, R], [yf(fig_h - 0.30), yf(fig_h - 0.30)], color=HAIR, lw=0.8)
    fig.text(L, yf(fig_h - 0.15), source, family=SANS, fontsize=7.5, color=MUTED, va="center")
    fig.text(R, yf(fig_h - 0.15), "Chile KPIs", family=SANS, fontsize=7.5, color=MUTED, va="center", ha="right")
    return fig


# =============================================================================
#  2 · Export cascade (waterfall)
# =============================================================================
def export_cascade(rows, total, title, kicker, subtitle, footnote, highlight=None):
    """Editorial waterfall: increments build up to a total column.

    rows      : list of (label, value, group)
    highlight : a label drawn in ACCENT instead of SLATE (the story mark)
    """
    labels  = [r[0] for r in rows]
    vals    = np.array([r[1] for r in rows], dtype=float)
    groups  = [r[2] for r in rows]
    bottoms = np.concatenate([[0], np.cumsum(vals)])[:-1]
    tops    = bottoms + vals
    money   = lambda v: f"${v:g}B"
    x, w    = np.arange(len(rows)), 0.62
    x_total = len(rows) + 0.6

    fig, ax = plt.subplots(figsize=(9.2, 5.6))
    fig.subplots_adjust(left=0.06, right=0.965, top=0.80, bottom=0.20)

    for i in range(len(rows)):
        c = ACCENT if labels[i] == highlight else SLATE
        ax.bar(x[i], vals[i], bottom=bottoms[i], width=w, color=c, zorder=3)
        ax.text(x[i], tops[i] + 1.4, money(vals[i]), ha="center", va="bottom",
                family=SANS, fontsize=8, color=INK, fontweight="bold")
    ax.bar(x_total, total, width=w, color=INK, zorder=3)
    ax.text(x_total, total + 1.4, money(total), ha="center", va="bottom",
            family=SANS, fontsize=9, color=INK, fontweight="bold")

    for i in range(len(rows) - 1):
        ax.plot([x[i] + w/2, x[i+1] - w/2], [tops[i], tops[i]], color=MUTED, lw=0.8, zorder=2)
    ax.plot([x[-1] + w/2, x_total - w/2], [tops[-1], tops[-1]], color=MUTED, lw=0.8, zorder=2)

    ymax = np.ceil(total / 25) * 25
    ax.set_ylim(0, ymax * 1.08)
    yticks = np.arange(0, ymax + 1, 25)
    ax.set_yticks(yticks)
    ax.set_yticklabels([f"${int(t)}B" for t in yticks], family=SANS, fontsize=8.5)
    ax.set_xticks(list(x) + [x_total])
    ax.set_xticklabels(labels + ["Total\nexports"], family=SANS, fontsize=8.5, color=SECOND)
    ax.tick_params(axis="x", length=0)
    ax.set_axisbelow(True)
    ax.grid(axis="x", visible=False)

    trans, seen = ax.get_xaxis_transform(), []
    for g in groups:
        if g not in seen:
            seen.append(g)
    for g in seen:
        idx = [i for i, gg in enumerate(groups) if gg == g]
        x0, x1 = x[idx[0]] - w/2, x[idx[-1]] + w/2
        ax.plot([x0, x1], [-0.135, -0.135], transform=trans, color=MUTED, lw=0.9, clip_on=False)
        ax.text((x0 + x1)/2, -0.175, g.upper(), transform=trans, ha="center", va="top",
                family=SANS, fontsize=7.5, color=SECOND, fontweight="bold")

    _masthead(fig, kicker, title, subtitle)
    fig.text(0.06, 0.045, footnote, family=SANS, fontsize=8, color=MUTED)
    fig.text(0.965, 0.045, "Source: illustrative figures", family=SANS, fontsize=7.5, color=MUTED, ha="right")
    return fig


# =============================================================================
#  3 · Trade balance waterfall + top export partners
# =============================================================================
def trade_overview(balance, partners, highlight="China"):
    """balance: list of (label, bottom, height, color, tag);
    partners: list of (country, % share, main products)."""
    fig = plt.figure(figsize=(9.2, 5.2))
    gs = gridspec.GridSpec(1, 2, width_ratios=[1.0, 1.15], left=0.065, right=0.965,
                           top=0.70, bottom=0.145, wspace=0.28)

    axA = fig.add_subplot(gs[0])
    x, w = np.arange(len(balance)), 0.55
    for i, (lab, bot, h, col, tag) in enumerate(balance):
        axA.bar(x[i], h, bottom=bot, width=w, color=col, zorder=3)
        axA.text(x[i], bot + h + 2.0, tag, ha="center", va="bottom",
                 family=SANS, fontsize=8.5, color=INK, fontweight="bold")
    axA.plot([x[0]+w/2, x[1]-w/2], [99.2, 99.2], color=MUTED, lw=0.8, zorder=2)
    axA.plot([x[1]+w/2, x[2]-w/2], [21.1, 21.1], color=MUTED, lw=0.8, zorder=2)
    axA.set_ylim(0, 112)
    axA.set_yticks([0, 25, 50, 75, 100])
    axA.set_yticklabels([f"${t}B" for t in [0, 25, 50, 75, 100]], fontsize=8.5)
    axA.set_xticks(x); axA.set_xticklabels([b[0] for b in balance], fontsize=9, color=SECOND)
    axA.tick_params(axis="x", length=0)
    axA.grid(axis="y"); axA.grid(axis="x", visible=False); axA.set_axisbelow(True)
    axA.set_title("Trade balance", loc="left", family=SERIF, fontsize=12, color=INK, pad=12)

    axB = fig.add_subplot(gs[1])
    names  = [p[0] for p in partners]
    shares = [p[1] for p in partners]
    prods  = [p[2] for p in partners]
    y = np.arange(len(partners))
    for i in range(len(partners)):
        col = ACCENT if names[i] == highlight else SLATE
        axB.barh(y[i], shares[i], height=0.34, color=col, zorder=3)
        axB.text(shares[i] + 0.9, y[i], f"~{shares[i]}%", va="center", ha="left",
                 family=SANS, fontsize=8.5, color=INK, fontweight="bold")
        axB.text(0.4, y[i] + 0.36, prods[i], va="center", ha="left",
                 family=SANS, fontsize=7.5, color=MUTED, style="italic")
    axB.set_yticks(y)
    axB.set_yticklabels(names, fontsize=9, color=SECOND, fontweight="bold")
    axB.set_ylim(len(partners) - 1 + 0.62, -0.62)
    axB.set_xlim(0, 46)
    axB.set_xticks([]); axB.grid(visible=False)
    axB.spines["bottom"].set_visible(False)
    axB.tick_params(axis="both", length=0)
    axB.set_title("Top export partners", loc="left", family=SERIF, fontsize=12, color=INK, pad=12)

    _masthead(fig, "TRADE · 2024", "A surplus, and who buys it",
              "China takes nearly two of every five export dollars")
    fig.text(0.065, 0.038, "Partner bylines list main products by value.",
             family=SANS, fontsize=7.5, color=MUTED)
    fig.text(0.965, 0.038, "Source: illustrative figures", family=SANS, fontsize=7.5, color=MUTED, ha="right")
    return fig


# =============================================================================
#  4 · GDP partition-with-explode (zoom)
# =============================================================================
def gdp_partition(top, industry, gdp_total):
    """top / industry : list of (name, $B, fill, in-segment note)."""
    XL, XR = 5.0, 95.0
    SPAN = XR - XL
    fig = plt.figure(figsize=(9.2, 6.0))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")

    def draw_bar(items, total, y0, y1):
        seg, x, gap = [], XL, 0.35
        for name, val, fill, note in items:
            w = val / total * SPAN
            ax.add_patch(Rectangle((x, y0), w - gap, y1 - y0, facecolor=fill, edgecolor="none", zorder=3))
            seg.append((name, val, x, x + w - gap, fill, note)); x += w
        return seg

    def label_inside(s, y0, y1, name_fs, val_fs):
        name, val, x0, x1, fill, note = s
        tc, h = _ink_on(fill), y1 - y0
        ax.text(x0+1.9, y1-2.6,        name.upper(),            family=SANS,  fontsize=name_fs, color=tc, fontweight="bold", va="center")
        ax.text(x0+1.9, y0+h*0.42,     f"${val:g}B",            family=SERIF, fontsize=val_fs,  color=tc, va="center")
        ax.text(x0+1.9, y0+h*0.42-2.7, f"{val/gdp_total*100:.0f}% of GDP", family=SANS, fontsize=7.7, color=tc, va="center")
        if note:
            ax.text(x0+1.9, y0+1.4, note, family=SANS, fontsize=7.3, color=tc, style="italic", va="center")

    TB0, TB1 = 74, 88
    seg_top = draw_bar(top, gdp_total, TB0, TB1)
    for s in seg_top:
        if s[3] - s[2] > 14:
            label_inside(s, TB0, TB1, 10, 15)
    agri, other = seg_top[2], seg_top[3]
    bx0, bx1 = agri[2], other[3]
    ax.plot([bx0, bx1], [TB1+1.2, TB1+1.2], color=MUTED, lw=0.9)
    ax.plot([bx0, bx0], [TB1+0.4, TB1+1.2], color=MUTED, lw=0.9)
    ax.plot([bx1, bx1], [TB1+0.4, TB1+1.2], color=MUTED, lw=0.9)
    ax.text((bx0+bx1)/2, TB1+5.4, f"Agriculture — ${agri[1]:g}B · {agri[1]/gdp_total*100:.0f}%",
            family=SANS, fontsize=7.6, color=SECOND, ha="center", va="center")
    ax.text((bx0+bx1)/2, TB1+2.9, f"Other — ${other[1]:g}B · {other[1]/gdp_total*100:.0f}%",
            family=SANS, fontsize=7.6, color=MUTED, ha="center", va="center")

    SB0, SB1 = 30, 44
    ind = seg_top[1]
    ax.add_patch(Polygon([(ind[2], TB0), (ind[3], TB0), (XR, SB1), (XL, SB1)], closed=True,
                         facecolor=SLATE_LT, alpha=0.16, edgecolor="none", zorder=1))
    ax.plot([ind[2], XL], [TB0, SB1], color=MUTED, lw=0.8, zorder=2)
    ax.plot([ind[3], XR], [TB0, SB1], color=MUTED, lw=0.8, zorder=2)
    ax.text(XL, SB1+2.4, "INDUSTRY, DISAGGREGATED", family=SANS, fontsize=8, color=SECOND, fontweight="bold", va="center")
    ax.text(XR, SB1+2.4, f"${sum(s[1] for s in industry):g}B · 30% of GDP",
            family=SANS, fontsize=8, color=MUTED, va="center", ha="right")

    seg_sub = draw_bar(industry, sum(s[1] for s in industry), SB0, SB1)
    for s in seg_sub:
        label_inside(s, SB0, SB1, 8.5, 13)

    mining = seg_sub[0]; mcx = (mining[2] + mining[3]) / 2
    ax.plot([mcx, mcx], [SB0, SB0-3.2], color=ACCENT, lw=1.3, zorder=2)
    ax.plot([XL, XR], [SB0-4.3, SB0-4.3], color=HAIR, lw=0.8)
    ax.text(XL, SB0-8.0, "THE KEY ASYMMETRY", family=SANS, fontsize=8, color=ACCENT, fontweight="bold", va="center")
    ax.text(XL, SB0-12.0, "Mining is ~13% of GDP (~\\$45B) — but earns ~60% of export revenue (~\\$59B).",
            family=SERIF, fontsize=11.5, color=INK, va="center")
    ax.text(XL, SB0-15.4, "Services dominate the domestic economy; mining dominates what Chile sells abroad.",
            family=SANS, fontsize=8.5, color=SECOND, style="italic", va="center")

    _masthead(fig, "DEEP DIVE · GDP", "Where GDP is actually generated", hl_in=0.62)
    fig.text(0.055, 0.03, "Shares of nominal GDP (~$350B). Industry sub-shares reconciled to the sector total.",
             family=SANS, fontsize=7.5, color=MUTED)
    fig.text(0.965, 0.03, "Source: illustrative figures", family=SANS, fontsize=7.5, color=MUTED, ha="right")
    return fig


# =============================================================================
#  5 · Mining deep-dive (copper protagonist, lithium supporting act)
# =============================================================================
def mining_deepdive(price_path):
    """price_path: list of (year_label, $/lb)."""
    fig = plt.figure(figsize=(9.2, 9.0))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
    L, R = 5.0, 95.0

    def kpi(x, y, value, label, caption, val_fs=19, val_color=INK):
        ax.text(x, y+3.4, label.upper(), fontsize=7.8, color=MUTED, fontweight="bold", family=SANS, va="center")
        ax.text(x, y, value, fontsize=val_fs, color=val_color, family=SERIF, va="center")
        if caption:
            ax.text(x, y-3.2, caption, fontsize=7.6, color=SECOND, family=SANS, style="italic", va="center")

    def share_bar(x0, x1, y, h, segments):
        ax.add_patch(Rectangle((x0, y), x1-x0, h, facecolor=SLATE_LT, alpha=0.35, edgecolor="none", zorder=2))
        cx, gap = x0, 0.3
        for frac, color in segments:
            w = (x1-x0)*frac
            ax.add_patch(Rectangle((cx, y), max(w-gap, 0), h, facecolor=color, edgecolor="none", zorder=3))
            cx += w

    def bar_legend(y, chile_color, chile_txt, rival_color, rival_txt):
        for xx, col, txt, tcol in [(5.4, chile_color, chile_txt, INK), (23, rival_color, rival_txt, SECOND)]:
            ax.add_patch(Rectangle((xx, y-0.7), 1.3, 1.4, facecolor=col, edgecolor="none", zorder=4))
            ax.text(xx+2.1, y, txt, fontsize=7.2, color=tcol, family=SANS, va="center")

    fig.add_artist(plt.Line2D([0.055, 0.965], [0.978, 0.978], color=ACCENT, lw=2.4,
                              transform=fig.transFigure, clip_on=False))
    fig.text(0.055, 0.955, "CHILE", family=SERIF, fontsize=17, color=INK, fontweight="bold")
    fig.text(0.145, 0.958, "DEEP DIVE · MINING", family=SANS, fontsize=9.5, color=ACCENT, fontweight="bold", va="center")
    fig.text(0.055, 0.923, "Everything flows from copper", family=SERIF, fontsize=13, color=INK)
    fig.text(0.965, 0.923, "Price, production and policy — one variable moves the economy",
             family=SERIF, fontsize=9.5, color=SECOND, style="italic", ha="right")

    ax.text(L, 89.2, "MINING IN THE ECONOMY", fontsize=8, color=MUTED, fontweight="bold", family=SANS, va="center")
    ctx = [("12–14%", "of GDP (direct · ~20% incl. indirect)"),
           ("57–60%", "of total exports"),
           ("$83.2B", "FDI pipeline · 2024–33 (COCHILCO)")]
    for (val, cap), x in zip(ctx, [L, 38, 68]):
        ax.text(x, 85.6, val, fontsize=15, color=SECOND, family=SERIF, va="center")
        ax.text(x, 82.6, cap, fontsize=7.6, color=MUTED, family=SANS, va="center")
    for xd in (35, 65):
        ax.plot([xd, xd], [82.2, 87.2], color=HAIR, lw=0.8)
    ax.plot([L, R], [80.2, 80.2], color=HAIR, lw=0.8)

    ax.text(L, 77.0, "COPPER", fontsize=13, color=ACCENT, fontweight="bold", family=SERIF, va="center")
    ax.plot([L, L+3.4], [74.6, 74.6], color=ACCENT, lw=2.2, solid_capstyle="butt")
    ax.text(L+16, 77.0, "#1 producer worldwide", fontsize=8.5, color=SECOND, family=SANS, style="italic", va="center")
    ax.text(L, 70.0, "GLOBAL SHARE OF OUTPUT", fontsize=7.8, color=MUTED, fontweight="bold", family=SANS, va="center")
    ax.text(L, 63.0, "24%", fontsize=52, color=ACCENT, family=SERIF, fontweight="bold", va="center")
    ax.text(L+21, 65.5, "#1", fontsize=15, color=INK, family=SERIF, fontweight="bold", va="center")
    ax.text(L+21, 61.5, "of world\ncopper output", fontsize=8.2, color=SECOND, family=SANS, va="center", linespacing=1.3)
    share_bar(L, 42, 53.5, 3.2, [(0.24, ACCENT), (0.14, MUTED)])
    bar_legend(50.6, ACCENT, "Chile 24% (#1)", MUTED, "DR Congo 14% (#2)")
    kpi(46, 70.5, "5.4M t", "Copper production 2025", "−1.6% YoY vs 2024", val_fs=21)
    kpi(46, 58.5, "~$50B", "Copper export value", "≈ 50% of all exports", val_fs=21)

    ax.text(70, 70.5, "COPPER PRICE", fontsize=7.8, color=MUTED, fontweight="bold", family=SANS, va="center")
    ax.text(70, 67.3, "$/lb · annual average, 2026 spot", fontsize=7.4, color=MUTED, family=SANS, style="italic", va="center")
    axp = fig.add_axes([0.70, 0.545, 0.255, 0.115]); axp.set_facecolor("none")
    yrs = [p[0] for p in price_path]; px = [p[1] for p in price_path]; xs = np.arange(len(price_path))
    axp.plot(xs, px, color=ACCENT, lw=2, zorder=3, solid_capstyle="round")
    axp.scatter(xs, px, s=26, color=ACCENT, zorder=4, edgecolor=PAPER, linewidth=1.5)
    for i, p in enumerate(px):
        axp.annotate(f"${p:.2f}", (xs[i], px[i]), textcoords="offset points", xytext=(0, 7),
                     ha="center", fontsize=7.6, color=INK, fontweight="bold", family=SANS)
    axp.set_xlim(-0.4, len(price_path)-0.6); axp.set_ylim(min(px)-0.6, max(px)+1.0)
    axp.set_xticks(xs); axp.set_xticklabels(yrs, fontsize=7.4, color=SECOND)
    axp.set_yticks([]); axp.grid(False)
    for s in ("top", "right", "left"):
        axp.spines[s].set_visible(False)
    axp.spines["bottom"].set_color(HAIR); axp.tick_params(length=0)
    ax.plot([L, R], [47.5, 47.5], color=HAIR, lw=0.8)

    ax.text(L, 44.0, "LITHIUM", fontsize=11, color=SLATE, fontweight="bold", family=SERIF, va="center")
    ax.plot([L, L+3.0], [42.0, 42.0], color=SLATE, lw=2.0, solid_capstyle="butt")
    ax.text(L+14, 44.0, "the emerging story", fontsize=8, color=SECOND, family=SANS, style="italic", va="center")
    ax.text(L, 38.5, "GLOBAL SHARE OF OUTPUT", fontsize=7.4, color=MUTED, fontweight="bold", family=SANS, va="center")
    ax.text(L, 33.0, "27%", fontsize=30, color=SLATE, family=SERIF, fontweight="bold", va="center")
    ax.text(L+13, 34.0, "#2", fontsize=11, color=INK, family=SERIF, fontweight="bold", va="center")
    ax.text(L+13, 31.0, "of world output", fontsize=7.8, color=SECOND, family=SANS, va="center")
    share_bar(L, 38, 26.5, 2.6, [(0.27, SLATE), (0.37, MUTED)])
    bar_legend(23.3, SLATE, "Chile 27% (#2)", MUTED, "Australia 37% (#1)")
    kpi(46, 37.5, "49,000 MT", "Production 2024", "+10.6% YoY", val_fs=15, val_color=SECOND)
    kpi(46, 27.5, "$2.9B", "Export value", "China takes 71%", val_fs=15, val_color=SECOND)
    kpi(70, 37.5, "~$14,000", "Carbonate price / MT", "battery grade", val_fs=15, val_color=SECOND)
    # lithium world-reserves figure removed — not a settled statistic

    ax.text(L, 20.5, "EXPORT VALUE — COPPER STILL DWARFS LITHIUM", fontsize=7.6, color=MUTED, fontweight="bold", family=SANS, va="center")
    ax.add_patch(Rectangle((L, 16.5), (R-L), 2.4, facecolor=ACCENT, edgecolor="none", zorder=3))
    ax.text(R-0.8, 17.7, "Copper  $50B", fontsize=8, color="#ffffff", family=SANS, fontweight="bold", ha="right", va="center")
    ax.add_patch(Rectangle((L, 13.1), (R-L)*(2.9/50), 2.4, facecolor=SLATE, edgecolor="none", zorder=3))
    ax.text(L+(R-L)*(2.9/50)+1.5, 14.3, "Lithium  $2.9B  (17× smaller)", fontsize=8, color=SECOND, family=SANS, va="center")

    ax.plot([L, R], [10.2, 10.2], color=HAIR, lw=0.8)
    ax.text(L, 8.0, "KEY OPERATORS", fontsize=7.4, color=MUTED, fontweight="bold", family=SANS, va="center")
    ax.text(L+13, 8.0, "Codelco (state) · BHP/Escondida · Anglo American · Antofagasta · Collahuasi · SQM · Albemarle",
            fontsize=7.8, color=SECOND, family=SANS, va="center")
    ax.text(L, 5.0, "Royalty (2024): 8–26% on RIOMA + 1% ad valorem; max effective ~46.5%.",
            fontsize=7.4, color=MUTED, family=SANS, va="center")
    fig.text(0.965, 0.028, "Sources: illustrative; 2025 output Cochilco, shares USGS/INN, copper spot metalcharts/TradingEconomics (Jul 2026)",
             family=SANS, fontsize=6.6, color=MUTED, ha="right")
    return fig


# =============================================================================
#  6 · Chile's major concentrators (horizontal bars) + context panel
# =============================================================================
def chile_concentrators(mines):
    """mines: list of (mine, operator, capacity_kt), ranked by capacity.
    Row 0 is highlighted (Escondida — the world's largest copper mine)."""
    fig = plt.figure(figsize=(9.2, 6.3))

    # header
    _masthead(fig, "DEEP DIVE · MINERAL PROCESSING", "The market is a nameable list of assets",
              "Chile's major copper concentrators — the flotation plants, one region")

    # left: horizontal bars, ranked by capacity
    ax = fig.add_axes([0.145, 0.135, 0.40, 0.63]); ax.set_facecolor("none")
    names = [m[0] for m in mines]; ops = [m[1] for m in mines]; cap = [m[2] for m in mines]
    y = np.arange(len(mines))
    for i in range(len(mines)):
        col = ACCENT if i == 0 else SLATE
        ax.barh(y[i], cap[i], height=0.40, color=col, zorder=3)
        ax.text(cap[i] + 18, y[i], f"{cap[i]:,} kt", va="center", ha="left",
                family=SANS, fontsize=8.2, color=INK, fontweight="bold")
        byline = f"{ops[i]}  ·  world's largest copper mine" if i == 0 else ops[i]
        ax.text(10, y[i] + 0.40, byline, va="center", ha="left",
                family=SANS, fontsize=7.2, color=MUTED, style="italic")
    ax.set_yticks(y); ax.set_yticklabels(names, fontsize=9.5, color=INK)
    ax.get_yticklabels()[0].set_fontweight("bold")   # Escondida
    ax.set_ylim(len(mines) - 1 + 0.7, -0.7)
    ax.set_xlim(0, max(cap) * 1.21)
    ax.set_xticks([]); ax.grid(visible=False)
    for s in ("top", "right", "bottom", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(length=0)
    ax.set_title("The largest concentrators, by output", loc="left", family=SERIF, fontsize=11, color=INK, pad=10)
    fig.text(0.145, 0.075,
             "+ Andina · Salvador · Ministro Hales · smaller plants  —  leach/SX-EW ops (e.g. Radomiro Tomic) excluded; ≥10 major plants, clustered in the north.",
             family=SANS, fontsize=7.4, color=SECOND)

    # divider between the bars and the context panel
    fig.add_artist(plt.Line2D([0.605, 0.605], [0.13, 0.80], color=HAIR, lw=0.8, transform=fig.transFigure, clip_on=False))

    # right: context panel — the cluster itself
    RX = 0.635
    fig.text(RX, 0.775, "ONE REGION, ONE CLUSTER", family=SANS, fontsize=8, color=ACCENT, fontweight="bold")

    def rstat(yy, val, cap_txt):
        fig.text(RX, yy, val, family=SERIF, fontsize=20, color=INK)
        fig.text(RX, yy - 0.050, cap_txt, family=SANS, fontsize=8, color=SECOND)

    rstat(0.700, "≥10", "major processing plants — nearly all in\nthe Atacama region and the north")
    rstat(0.560, "5 operators", "Codelco · BHP · Anglo American\nAntofagasta · Glencore")

    fig.add_artist(plt.Line2D([RX, 0.965], [0.430, 0.430], color=HAIR, lw=0.8, transform=fig.transFigure, clip_on=False))
    fig.text(RX, 0.390, "WHY DENSITY MATTERS", family=SANS, fontsize=8, color=MUTED, fontweight="bold")
    fig.text(RX, 0.350, "Prove a solution at one site and the", family=SERIF, fontsize=9.7, color=INK)
    fig.text(RX, 0.320, "neighbours become viable targets.", family=SERIF, fontsize=9.7, color=INK)
    fig.text(RX, 0.275, "Clustering cuts customer-acquisition cost", family=SANS, fontsize=8, color=SECOND, style="italic")
    fig.text(RX, 0.248, "and speeds technology transfer between", family=SANS, fontsize=8, color=SECOND, style="italic")
    fig.text(RX, 0.221, "competing operators.", family=SANS, fontsize=8, color=SECOND, style="italic")

    fig.text(0.965, 0.03, "Copper-in-concentrate, 2024 · kt (approx.). Escondida excludes ~200 kt SX-EW cathode. Source: company FY2024 reports · Cochilco",
             family=SANS, fontsize=6.8, color=MUTED, ha="right")
    return fig


# =============================================================================
#  7 · Global copper production concentration (vertical bars) + leadership
# =============================================================================
def copper_concentration(prod, note):
    """prod: list of (country, production share %), ranked desc; row 0 highlighted.
    note: caption for the long tail (the countries not shown as bars)."""
    fig = plt.figure(figsize=(9.2, 5.6))

    # header
    _masthead(fig, "DEEP DIVE · MINERAL PROCESSING", "A concentrated world — and Chile leads it",
              "Copper mine production by country, 2025 · % of world")

    # left (~75%): vertical production bars
    ax = fig.add_axes([0.065, 0.20, 0.60, 0.53]); ax.set_facecolor("none")
    ax.grid(False)
    names = [p[0] for p in prod]; sh = [p[1] for p in prod]; x = np.arange(len(prod))
    for i in range(len(prod)):
        ax.bar(x[i], sh[i], width=0.62, color=ACCENT if i == 0 else SLATE, zorder=3)
        ax.text(x[i], sh[i] + 0.8, f"{sh[i]:.1f}%", ha="center", va="bottom",
                family=SANS, fontsize=9, color=INK, fontweight="bold")
    ax.set_xticks(x); ax.set_xticklabels(names, fontsize=9, color=SECOND)
    ax.set_ylim(0, 30); ax.set_yticks([]); ax.tick_params(length=0)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(HAIR)
    n5 = min(5, len(prod)) - 1          # bracket over the top five
    ax.plot([-0.4, n5 + 0.4], [27, 27], color=MUTED, lw=0.9)
    ax.plot([-0.4, -0.4], [26.3, 27], color=MUTED, lw=0.9)
    ax.plot([n5 + 0.4, n5 + 0.4], [26.3, 27], color=MUTED, lw=0.9)
    ax.text(n5 / 2.0, 28.0, "Top 5 = 62% of world output", ha="center", fontsize=8.5,
            color=SECOND, family=SANS, fontweight="bold")
    ax.set_xlim(-0.7, len(prod) - 0.3)
    fig.text(0.065, 0.085, note, family=SANS, fontsize=7.6, color=SECOND)

    # divider
    fig.add_artist(plt.Line2D([0.70, 0.70], [0.10, 0.80], color=HAIR, lw=0.8, transform=fig.transFigure, clip_on=False))

    # right (~25%): structural-dominance stats
    RX = 0.725
    fig.text(RX, 0.775, "STRUCTURAL, NOT CYCLICAL", family=SANS, fontsize=8, color=ACCENT, fontweight="bold")

    def rstat(yy, val, cap_txt):
        fig.text(RX, yy, val, family=SERIF, fontsize=18, color=INK)
        fig.text(RX, yy - 0.052, cap_txt, family=SANS, fontsize=7.6, color=SECOND)

    rstat(0.695, "21.3%", "of world copper reserves —\nthe largest of any nation")
    rstat(0.545, "40+ years", "as the world's #1 producer —\nfour decades unbroken")
    rstat(0.395, "≈30%", "of world concentrator capacity —\nroughly 5× the next country")

    fig.text(0.965, 0.03, "Source: Valyu Deep Research · USGS 2025 · ICSG · company reports",
             family=SANS, fontsize=6.8, color=MUTED, ha="right")
    return fig


# =============================================================================
#  8 · Margin-crisis tree — root cause diagram
# =============================================================================
def margin_crisis_tree(erosion, causes, consequence, deck=False):
    """erosion    : list of (year, cost-advantage %), the collapsing trunk;
                 the final point is drawn dashed (a projection).
    causes     : list of (name, metric, metric_label, [descriptor lines]) — the branches.
    consequence: (headline, [support lines]) for the outcome strip.
    deck       : True renders a wide 16:9 canvas for slide decks."""
    fig = plt.figure(figsize=(12.8, 6.55) if deck else (9.2, 6.9))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")

    def node(x0, y0, w, h, face, edge=HAIR, lw=0.8):
        ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0,rounding_size=1.4",
                     facecolor=face, edgecolor=edge, lw=lw, zorder=3, mutation_aspect=0.6))

    # header
    _masthead(fig, "DEEP DIVE · MARGIN CRISIS", "Why analytics stopped being optional",
              "Chile's cost moat, disaggregated into three pressures",
              x0=0.035 if deck else 0.055, hl_in=0.64)

    # ROOT node — the collapsing cost advantage
    RX0, RY0, RW, RH = 22, 74, 56, 14
    node(RX0, RY0, RW, RH, "#eef0f0", edge=SLATE_LT, lw=1.0)
    ax.plot([RX0+2, RX0+5.2], [RY0+RH-2.4, RY0+RH-2.4], color=ACCENT, lw=2.2, solid_capstyle="butt")
    ax.text(RX0+2, RY0+RH-4.6, "THE MARGIN CRISIS", family=SANS, fontsize=8, color=ACCENT, fontweight="bold", va="center")
    ax.text(RX0+2, RY0+RH-8.2, "Chile's cost advantage over the", family=SERIF, fontsize=9.5, color=INK, va="center")
    ax.text(RX0+2, RY0+RH-11.2, "global average is collapsing", family=SERIF, fontsize=9.5, color=INK, va="center")
    # mini erosion sparkline
    axs = fig.add_axes([0.545, 0.775, 0.165, 0.085]); axs.set_facecolor("none")
    yy = [e[1] for e in erosion]; xs = np.arange(len(erosion))
    axs.plot(xs[:-1], yy[:-1], color=ACCENT, lw=2, zorder=3, solid_capstyle="round")
    axs.plot(xs[-2:], yy[-2:], color=ACCENT, lw=2, zorder=3, ls=(0, (2.2, 2.2)))  # projection, dashed
    axs.scatter(xs, yy, s=22, color=ACCENT, zorder=4, edgecolor=PAPER, linewidth=1.3)
    labs = ["17%", "8–10%", "~4%"]
    for i, v in enumerate(yy):
        axs.annotate(labs[i] if i < len(labs) else f"{v}%", (xs[i], v), textcoords="offset points",
                     xytext=(0, 6), ha="center", fontsize=7.4, color=INK, fontweight="bold", family=SANS)
    axs.set_xlim(-0.4, len(erosion)-0.6); axs.set_ylim(0, max(yy)*1.35)
    axs.set_xticks(xs); axs.set_xticklabels([e[0] for e in erosion], fontsize=7, color=SECOND)
    axs.set_yticks([]); axs.grid(False)
    for s in ("top", "right", "left"):
        axs.spines[s].set_visible(False)
    axs.spines["bottom"].set_color(HAIR); axs.tick_params(length=0)

    # branch connectors (root -> 3 cards)
    cx = [22, 50, 78]
    ax.plot([50, 50], [RY0, 71.5], color=MUTED, lw=1.0, zorder=1)
    ax.plot([cx[0], cx[-1]], [71.5, 71.5], color=MUTED, lw=1.0, zorder=1)
    for c in cx:
        ax.plot([c, c], [71.5, 64], color=MUTED, lw=1.0, zorder=1)

    # cause cards
    CW, CY0, CH = 27, 36, 28
    for c, (name, metric, mlab, desc) in zip(cx, causes):
        x0 = c - CW/2
        node(x0, CY0, CW, CH, PAPER)
        ax.plot([x0+2, x0+5.2], [CY0+CH-2.6, CY0+CH-2.6], color=ACCENT, lw=2, solid_capstyle="butt")
        ax.text(x0+2, CY0+CH-5.2, name, family=SERIF, fontsize=10.5, color=INK, fontweight="bold", va="center")
        ax.text(x0+2, CY0+CH-13.0, metric, family=SERIF, fontsize=27, color=ACCENT, va="center")
        ax.text(x0+2, CY0+CH-17.6, mlab, family=SANS, fontsize=7.4, color=MUTED, style="italic", va="center")
        for j, line in enumerate(desc):
            ax.text(x0+2, CY0+CH-21.0-j*2.6, line, family=SANS, fontsize=7.6, color=SECOND, va="center")

    # converging connectors (3 cards -> consequence)
    BUS = 28.5
    for c in cx:
        ax.plot([c, c], [CY0, BUS], color=MUTED, lw=1.0, zorder=1)
    ax.plot([cx[0], cx[-1]], [BUS, BUS], color=MUTED, lw=1.0, zorder=1)
    ax.plot([50, 50], [BUS, 21.5], color=MUTED, lw=1.0, zorder=1)

    # consequence strip
    headline, support = consequence
    node(9, 8, 82, 13.5, "#f7ecec", edge="#e6c9c9", lw=0.9)
    ax.plot([11, 11], [9.8, 19.7], color=ACCENT, lw=2.4, solid_capstyle="butt", zorder=4)
    ax.text(13, 18.7, "THE CONSEQUENCE", family=SANS, fontsize=8, color=ACCENT, fontweight="bold", va="center")
    ax.text(13, 15.4, headline, family=SERIF, fontsize=10.5, color=INK, va="center")
    for j, line in enumerate(support):
        ax.text(13, 12.3 - j*2.5, line, family=SANS, fontsize=7.8, color=SECOND, style="italic", va="center")

    fig.text(0.965, 0.018, "Source: CRU Group (2025) · Valyu Deep Research", family=SANS, fontsize=6.8, color=MUTED, ha="right")
    return fig


# =============================================================================
#  9 · Capital deployment & investment pipeline
# =============================================================================
def capital_pipeline(hero, split, codelco, milestones, takeaway, deck=False):
    """hero       : list of (value, LABEL, [caption lines]) — three headline stats.
    split      : (brownfield %, greenfield %) share of pipeline capex.
    codelco    : (actual_label, actual $B, guidance_label, lo $B, hi $B).
    milestones : list of (value, caption) for the 2026 column.
    takeaway   : (headline, [support lines]) for the closing strip.
    deck       : True renders a wide 16:9 canvas for slide decks."""
    fig = plt.figure(figsize=(12.8, 6.55) if deck else (9.2, 6.6))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
    L, R = 5.5, 94.5

    def node(x0, y0, w, h, face, edge=HAIR, lw=0.8):
        ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0,rounding_size=1.4",
                     facecolor=face, edgecolor=edge, lw=lw, zorder=3, mutation_aspect=0.6))

    # header
    _masthead(fig, "DEEP DIVE · CAPITAL", "The response: a $105B bet on existing plants",
              "Capital deployment & the investment pipeline, 2025–2034",
              x0=0.035 if deck else 0.055, hl_in=0.64)

    # hero stat band
    ax.text(L, 87.0, "THE INVESTMENT SIGNAL", family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")
    for (val, lab, caps), x in zip(hero, [L, 37, 67]):
        ax.text(x, 82.6, lab, family=SANS, fontsize=7.8, color=MUTED, fontweight="bold", va="center")
        ax.text(x, 78.2, val, family=SERIF, fontsize=24, color=INK, va="center")
        for j, cap in enumerate(caps):
            ax.text(x, 74.0 - j*2.3, cap, family=SANS, fontsize=7.6, color=SECOND, va="center")
    for xd in (34, 64):
        ax.plot([xd, xd], [71.5, 84.0], color=HAIR, lw=0.8)
    ax.plot([L, R], [69.3, 69.3], color=HAIR, lw=0.8)

    # brownfield / greenfield split — the story mark
    brown, green = split
    ax.text(L, 66.2, "WHERE THE CAPITAL LANDS", family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")
    bw = (R - L) * brown / 100.0
    ax.add_patch(Rectangle((L, 57.5), bw - 0.3, 5.5, facecolor=ACCENT, edgecolor="none", zorder=3))
    ax.add_patch(Rectangle((L + bw, 57.5), (R - L) - bw, 5.5, facecolor=SLATE_LT, edgecolor="none", zorder=3))
    ax.text(L + 1.6, 61.5, f"BROWNFIELD — {brown:g}%", family=SANS, fontsize=10,
            color="#ffffff", fontweight="bold", va="center")
    ax.text(L + 1.6, 59.0, "expanding & optimising plants that already exist", family=SANS,
            fontsize=7.5, color="#ffffff", style="italic", va="center")
    ax.text(L + bw + 1.6, 61.5, f"GREENFIELD — {green:g}%", family=SANS, fontsize=8.2,
            color=INK, fontweight="bold", va="center")
    ax.text(L + bw + 1.6, 59.0, "new development", family=SANS, fontsize=7.2,
            color=SECOND, style="italic", va="center")
    ax.text(L, 54.2, "Brownfield capex buys throughput, recovery and lower energy intensity — precisely the levers analytics pulls.",
            family=SANS, fontsize=8, color=SECOND, style="italic", va="center")
    ax.plot([L, R], [51.3, 51.3], color=HAIR, lw=0.8)

    # left: Codelco capex bars
    a_lab, a_val, g_lab, g_lo, g_hi = codelco
    xsc = lambda v: L + v / 7.0 * (50 - L)
    ax.text(L, 48.0, "CODELCO CAPEX — $B / YEAR", family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")
    ax.text(L, 44.4, a_lab.upper(), family=SANS, fontsize=7, color=MUTED, fontweight="bold", va="center")
    ax.add_patch(Rectangle((L, 40.9), xsc(a_val) - L, 2.8, facecolor=SLATE, edgecolor="none", zorder=3))
    ax.text(xsc(a_val) + 1.2, 42.3, f"${a_val:g}B", family=SANS, fontsize=8.5, color=INK, fontweight="bold", va="center")
    ax.text(L, 37.4, g_lab.upper(), family=SANS, fontsize=7, color=MUTED, fontweight="bold", va="center")
    ax.add_patch(Rectangle((L, 33.9), xsc(g_lo) - L, 2.8, facecolor=SLATE, edgecolor="none", zorder=3))
    ax.add_patch(Rectangle((xsc(g_lo), 33.9), xsc(g_hi) - xsc(g_lo), 2.8, facecolor=SLATE_LT, edgecolor="none", zorder=3))
    ax.text(xsc(g_hi) + 1.2, 35.3, f"${g_lo:g}–{g_hi:g}B", family=SANS, fontsize=8.5, color=INK, fontweight="bold", va="center")
    ax.text(L, 30.4, "Codelco ≈ 30% of Chilean copper output — the state anchor of the pipeline.",
            family=SANS, fontsize=7.4, color=SECOND, style="italic", va="center")

    # divider + right: 2026 milestones
    ax.plot([55, 55], [29.5, 48.5], color=HAIR, lw=0.8)
    RX = 58.5
    ax.text(RX, 48.0, "2026 — THE MILESTONE YEAR", family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")
    for (val, cap), yy in zip(milestones, [43.0, 34.8]):
        ax.text(RX, yy, val, family=SERIF, fontsize=15, color=INK, va="center")
        ax.text(RX, yy - 2.8, cap, family=SANS, fontsize=7.6, color=SECOND, va="center")

    # takeaway strip — calm slate, the counterweight to the crisis red
    head, support = takeaway
    node(9, 8, 82, 13.5, "#eef0f0", edge=SLATE_LT, lw=0.9)
    ax.plot([11, 11], [9.8, 19.7], color=SLATE, lw=2.4, solid_capstyle="butt", zorder=4)
    ax.text(13, 18.7, "THE READ-THROUGH", family=SANS, fontsize=8, color=SLATE, fontweight="bold", va="center")
    ax.text(13, 15.4, head, family=SERIF, fontsize=10.5, color=INK, va="center")
    for j, line in enumerate(support):
        ax.text(13, 12.3 - j*2.5, line, family=SANS, fontsize=7.8, color=SECOND, style="italic", va="center")

    fig.text(0.965, 0.018, "Sources: Industrial Info · MINING.COM · Codelco Dec-2024 results · Valyu Deep Research",
             family=SANS, fontsize=6.8, color=MUTED, ha="right")
    return fig


# =============================================================================
#  10 · Market structure — state & private mix
# =============================================================================
def market_structure(split, state, private, takeaway):
    """split   : (state %, private %) of Chilean copper production.
    state   : (name, [mandate lines], capex_value, capex_caption).
    private : (name, mandate_line, [(operator, flagship asset), ...], note).
    takeaway: one closing serif line."""
    fig = plt.figure(figsize=(9.2, 5.0))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
    L, R = 5.5, 94.5

    # header
    _masthead(fig, "DEEP DIVE · MARKET STRUCTURE", "One industry, two mandates",
              "State & private mix — who decides how the capex is spent")

    s_pct, p_pct = split
    s_name, s_mandate, s_capex, s_capcap = state
    p_name, p_mandate, p_ops, p_note = private
    xsplit = L + (R - L) * s_pct / 100.0

    # ownership split bar
    ax.text(L, 80.5, "WHO OWNS THE PRODUCTION — SHARE OF CHILEAN COPPER OUTPUT",
            family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")
    ax.add_patch(Rectangle((L, 70), xsplit - L - 0.3, 7, facecolor=SLATE, edgecolor="none", zorder=3))
    ax.add_patch(Rectangle((xsplit, 70), R - xsplit, 7, facecolor=SLATE_LT, edgecolor="none", zorder=3))
    ax.text(L + 1.6, 74.9, f"{s_name.upper()} — {s_pct:g}%", family=SANS, fontsize=9.5,
            color="#ffffff", fontweight="bold", va="center")
    ax.text(L + 1.6, 72.1, "state-owned", family=SANS, fontsize=7.3, color="#ffffff", style="italic", va="center")
    ax.text(xsplit + 1.6, 74.9, f"{p_name.upper()} — {p_pct:g}%", family=SANS, fontsize=9.5,
            color=INK, fontweight="bold", va="center")
    ax.text(xsplit + 1.6, 72.1, "large-cap miners", family=SANS, fontsize=7.3, color=SECOND, style="italic", va="center")

    # left column — the state
    ax.text(L, 62.5, "MANDATE", family=SANS, fontsize=7.5, color=MUTED, fontweight="bold", va="center")
    for j, line in enumerate(s_mandate):
        ax.text(L, 58.4 - j*3.4, line, family=SERIF, fontsize=10, color=INK, va="center")
    ax.text(L, 47.0, "ANNUAL CAPEX", family=SANS, fontsize=7.5, color=MUTED, fontweight="bold", va="center")
    ax.text(L, 42.0, s_capex, family=SERIF, fontsize=17, color=INK, va="center")
    ax.text(L, 37.8, s_capcap, family=SANS, fontsize=7.5, color=SECOND, style="italic", va="center")

    # divider between columns, aligned with the bar split
    ax.plot([xsplit, xsplit], [33, 64], color=HAIR, lw=0.8)

    # right column — the private operators
    PX = xsplit + 2.2
    ax.text(PX, 62.5, "MANDATE", family=SANS, fontsize=7.5, color=MUTED, fontweight="bold", va="center")
    ax.text(PX, 58.4, p_mandate, family=SERIF, fontsize=10, color=INK, va="center")
    ax.text(PX, 52.4, "OPERATOR · FLAGSHIP ASSET", family=SANS, fontsize=7.5, color=MUTED, fontweight="bold", va="center")
    for j, (op, asset) in enumerate(p_ops):
        yy = 48.4 - j*3.6
        ax.text(PX, yy, op, family=SANS, fontsize=8.3, color=INK, fontweight="bold", va="center")
        ax.text(PX + 17, yy, asset, family=SANS, fontsize=8.0, color=SECOND, va="center")
    ax.text(PX, 48.4 - len(p_ops)*3.6, p_note, family=SANS, fontsize=7.5, color=MUTED, style="italic", va="center")

    # takeaway
    ax.plot([L, R], [24, 24], color=HAIR, lw=0.8)
    ax.text(L, 17.5, takeaway, family=SERIF, fontsize=10.2, color=INK, va="center")

    fig.text(0.965, 0.032, "Sources: Codelco Dec-2024 results · Valyu Deep Research",
             family=SANS, fontsize=6.8, color=MUTED, ha="right")
    return fig


# =============================================================================
#  11 · Competitive landscape — insight-first zoom on the vendor market
# =============================================================================
def competitive_landscape(patterns, paradox, tiers, wildcard, deck=False):
    """patterns : four (num, title, [desc lines]) insight columns.
    paradox  : (claims, observed) — claims = [(value, [caption lines])],
               observed = (big value, [caption lines]).
    tiers    : three (name, members, [strength lines], proof value, [proof caption lines]).
    wildcard : (LABEL, headline, [support lines]) for the closing strip.
    deck     : True renders a wide 16:9 canvas for slide decks."""
    fig = plt.figure(figsize=(12.8, 6.55) if deck else (9.2, 7.2))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
    L, R = 5.5, 94.5

    def node(x0, y0, w, h, face, edge=HAIR, lw=0.8):
        ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0,rounding_size=1.4",
                     facecolor=face, edgecolor=edge, lw=lw, zorder=3, mutation_aspect=0.6))

    _masthead(fig, "DEEP DIVE · COMPETITIVE LANDSCAPE", "The market no one has claimed — yet",
              "Honeywell's assets meet the market's moment", x0=0.035 if deck else 0.055, hl_in=0.60)

    # band 1 — the four patterns
    ax.text(L, 88.5, "FOUR PATTERNS, ONE READING", family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")
    colw = (R - L) / 4.0
    for i, (num, title, desc) in enumerate(patterns):
        x = L + i * colw
        if i > 0:
            ax.plot([x - 1.6, x - 1.6], [74.2, 85.6], color=HAIR, lw=0.8)
        ax.text(x, 84.6, num, family=SANS, fontsize=8, color=ACCENT, fontweight="bold", va="center")
        ax.text(x, 81.9, title, family=SERIF, fontsize=10, color=INK, fontweight="bold", va="center")
        for j, line in enumerate(desc):
            ax.text(x, 79.0 - j*2.3, line, family=SANS, fontsize=7.3, color=SECOND, va="center")
    ax.plot([L, R], [71.6, 71.6], color=HAIR, lw=0.8)

    # band 2 — the Honeywell paradox
    claims, observed = paradox
    ax.text(L, 68.6, "HONEYWELL'S HEAD START", family=SANS, fontsize=8, color=ACCENT, fontweight="bold", va="center")
    ax.text(L, 65.2, "ASSETS ALREADY IN PLACE (COMPANY-REPORTED)", family=SANS, fontsize=7.2, color=MUTED, fontweight="bold", va="center")
    for (val, caps), x in zip(claims, [L, 22.5, 39]):
        ax.text(x, 61.2, val, family=SERIF, fontsize=15, color=INK, va="center")
        for j, cap in enumerate(caps):
            ax.text(x, 57.8 - j*2.2, cap, family=SANS, fontsize=7.2, color=SECOND, va="center")
    ax.plot([56.5, 56.5], [53.5, 66.5], color=HAIR, lw=0.8)
    o_label, o_lines, o_sub = observed
    ax.text(60.5, 65.2, o_label, family=SANS, fontsize=7.2, color=ACCENT, fontweight="bold", va="center")
    for j, line in enumerate(o_lines):
        ax.text(60.5, 62.0 - j*2.9, line, family=SERIF, fontsize=9.8, color=INK, va="center")
    ax.text(60.5, 62.0 - len(o_lines)*2.9 - 0.5, o_sub, family=SANS, fontsize=7.4,
            color=SECOND, style="italic", va="center")
    ax.plot([L, R], [51.8, 51.8], color=HAIR, lw=0.8)

    # band 3 — the three tiers, each with one proof point
    ax.text(L, 48.8, "THE FIELD — THREE TIERS, ONE STRUCTURAL EDGE", family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")
    for (name, members, strength, pval, pcaps), x in zip(tiers, [L, 37, 69]):
        if x > L:
            ax.plot([x - 2.8, x - 2.8], [23.0, 46.4], color=HAIR, lw=0.8)
        ax.text(x, 45.4, name, family=SERIF, fontsize=10, color=INK, fontweight="bold", va="center")
        ax.text(x, 42.9, members, family=SANS, fontsize=7.2, color=MUTED, va="center")
        for j, line in enumerate(strength):
            ax.text(x, 40.2 - j*2.2, line, family=SANS, fontsize=7.4, color=SECOND, va="center")
        ax.text(x, 32.4, "PROOF POINT", family=SANS, fontsize=6.8, color=MUTED, fontweight="bold", va="center")
        ax.text(x, 28.9, pval, family=SERIF, fontsize=14, color=INK, va="center")
        for j, cap in enumerate(pcaps):
            ax.text(x, 25.9 - j*2.2, cap, family=SANS, fontsize=7.2, color=SECOND, style="italic", va="center")

    # band 4 — the wild card strip
    w_label, w_head, w_support = wildcard
    node(9, 6.5, 82, 13.5, "#f7ecec", edge="#e6c9c9", lw=0.9)
    ax.plot([11, 11], [8.3, 18.2], color=ACCENT, lw=2.4, solid_capstyle="butt", zorder=4)
    ax.text(13, 17.2, w_label, family=SANS, fontsize=8, color=ACCENT, fontweight="bold", va="center")
    ax.text(13, 13.9, w_head, family=SERIF, fontsize=10.5, color=INK, va="center")
    for j, line in enumerate(w_support):
        ax.text(13, 10.8 - j*2.5, line, family=SANS, fontsize=7.8, color=SECOND, style="italic", va="center")

    fig.text(0.965, 0.016, "Source: Valyu Deep Research — vendor-reported figures flagged as such; refs cited in the notes below",
             family=SANS, fontsize=6.8, color=MUTED, ha="right")
    return fig


# =============================================================================
#  12 · Market sizing — umbrella categories + zoom into the wedge
# =============================================================================
def market_sizing(segments, zoom, takeaway, deck=False):
    """segments: list of (name, byline, value $B, value_label, proj $B or None, right_note);
               the LAST row is the highlighted sliver the zoom explodes.
    zoom    : (title, rows, note) — rows = [(year, wedge_lo, wedge_hi, total, end_label)] in $M.
    takeaway: (LABEL, headline, [support lines]).
    deck    : True renders a wide 16:9 canvas for slide decks."""
    fig = plt.figure(figsize=(12.8, 6.55) if deck else (9.2, 7.2))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
    L, R = 5.5, 94.5

    def node(x0, y0, w, h, face, edge=HAIR, lw=0.8):
        ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0,rounding_size=1.4",
                     facecolor=face, edgecolor=edge, lw=lw, zorder=3, mutation_aspect=0.6))

    _masthead(fig, "DEEP DIVE · MARKET SIZING", "Billions on paper, millions in practice",
              "No analyst measures the concentrator wedge — so we zoom in on it",
              x0=0.035 if deck else 0.055, hl_in=0.60)

    # umbrella categories (linear $B scale; ghost bars = projection, the CAGR cue)
    ax.text(L, 88.8, "WHAT THE ANALYSTS MEASURE — UMBRELLA CATEGORIES, $B",
            family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")
    XMAX = 23.0
    xu = lambda v: v / XMAX * (R - L)
    ybs = [78, 68, 58, 48]
    for (name, byline, val, vlab, proj, note), yb in zip(segments, ybs):
        hl = (yb == ybs[-1])
        col = ACCENT if hl else SLATE
        ax.text(L, yb + 7.2, name, family=SANS, fontsize=9, color=INK, fontweight="bold", va="center")
        ax.text(R, yb + 7.2, note, family=SANS, fontsize=7.3, color=MUTED, va="center", ha="right")
        ax.text(L, yb + 4.9, byline, family=SANS, fontsize=7.2, color=SECOND, style="italic", va="center")
        ax.add_patch(Rectangle((L, yb), max(xu(val), 0.45), 3.0, facecolor=col, edgecolor="none", zorder=3))
        if proj and xu(proj - val) > 0.5:
            ax.add_patch(Rectangle((L + xu(val), yb), xu(proj - val), 3.0,
                                   facecolor=col, alpha=0.22, edgecolor="none", zorder=3))
        ax.text(L + max(xu(val), 0.45) + 1.0, yb + 1.5, vlab, family=SANS, fontsize=8.3,
                color=ACCENT if hl else INK, fontweight="bold", va="center", zorder=5)

    # zoom trapezoid: the sliver explodes into the panel below
    zt, zrows, znote = zoom
    sy, py = 48.0, 41.5
    ax.add_patch(Polygon([(L, sy), (L + 1.4, sy), (R, py), (L, py)], closed=True,
                         facecolor=SLATE_LT, alpha=0.13, edgecolor="none", zorder=1))
    ax.plot([L, L], [sy, py], color=MUTED, lw=0.8, zorder=2)
    ax.plot([L + 1.4, R], [sy, py], color=MUTED, lw=0.8, zorder=2)
    ax.text(L, 38.8, zt, family=SANS, fontsize=8, color=ACCENT, fontweight="bold", va="center")

    XZ0, ZMAX = 14.0, 120.0
    xz = lambda v: XZ0 + v / ZMAX * (R - XZ0)
    for (year, wlo, whi, total, elab), yb in zip(zrows, [31.6, 24.8]):
        ax.text(L, yb + 1.6, year, family=SANS, fontsize=7.5, color=MUTED, fontweight="bold", va="center")
        ax.text(R, yb + 4.6, elab, family=SANS, fontsize=7.6, color=SECOND, va="center", ha="right")
        ax.add_patch(Rectangle((XZ0, yb), xz(wlo) - XZ0, 3.2, facecolor=ACCENT, edgecolor="none", zorder=3))
        ax.add_patch(Rectangle((xz(wlo), yb), xz(whi) - xz(wlo), 3.2, facecolor=ACCENT, alpha=0.4, edgecolor="none", zorder=3))
        ax.add_patch(Rectangle((xz(whi), yb), xz(total) - xz(whi), 3.2, facecolor=SLATE_LT, alpha=0.5, edgecolor="none", zorder=3))
        ax.text(XZ0 + 1.2, yb + 1.6, "THE CONCENTRATOR WEDGE", family=SANS, fontsize=7.6,
                color="#ffffff", fontweight="bold", va="center", zorder=5)
    ax.text(XZ0, 21.4, znote, family=SANS, fontsize=7.4, color=SECOND, style="italic", va="center")

    # takeaway strip
    t_label, t_head, t_support = takeaway
    node(9, 5.5, 82, 13.5, "#eef0f0", edge=SLATE_LT, lw=0.9)
    ax.plot([11, 11], [7.3, 17.2], color=SLATE, lw=2.4, solid_capstyle="butt", zorder=4)
    ax.text(13, 16.2, t_label, family=SANS, fontsize=8, color=SLATE, fontweight="bold", va="center")
    ax.text(13, 12.9, t_head, family=SERIF, fontsize=10.5, color=INK, va="center")
    for j, line in enumerate(t_support):
        ax.text(13, 9.8 - j*2.5, line, family=SANS, fontsize=7.8, color=SECOND, style="italic", va="center")

    fig.text(0.965, 0.016, "Sources: Global Growth Insights · SNS/M&M/Metastat · MRF/Precedence · Valyu Deep Research estimates",
             family=SANS, fontsize=6.8, color=MUTED, ha="right")
    return fig


# =============================================================================
#  13 · Geographic opportunity — where the market actually lives
# =============================================================================
def geo_opportunity(rows, takeaway, aside=None):
    """rows: list of (country, TAG, lo %, hi %, byline, emphasis) with emphasis in
          {"primary", "second", "rest"} — controls color, not order (order = rank).
    takeaway: (LABEL, headline, [support lines]).
    aside   : optional (LABEL, value, [caption lines]) block filling the right side."""
    fig = plt.figure(figsize=(9.2, 6.2))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
    L, R = 5.5, 94.5

    def node(x0, y0, w, h, face, edge=HAIR, lw=0.8):
        ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0,rounding_size=1.4",
                     facecolor=face, edgecolor=edge, lw=lw, zorder=3, mutation_aspect=0.6))

    # header
    fig.add_artist(plt.Line2D([0.055, 0.965], [0.970, 0.970], color=ACCENT, lw=2.4,
                              transform=fig.transFigure, clip_on=False))
    fig.text(0.055, 0.944, "CHILE", family=SERIF, fontsize=17, color=INK, fontweight="bold")
    fig.text(0.155, 0.947, "DEEP DIVE · WHERE THE MONEY FLOWS", family=SANS, fontsize=9.5,
             color=ACCENT, fontweight="bold", va="center")
    fig.text(0.055, 0.905, "The geographic hourglass", family=SERIF, fontsize=13, color=INK)
    fig.text(0.965, 0.905, "Share of the global concentrator-analytics opportunity, ranked",
             family=SERIF, fontsize=9.3, color=SECOND, style="italic", ha="right")

    barcol = {"primary": ACCENT, "second": SLATE, "rest": SLATE_LT}
    tagcol = {"primary": ACCENT, "second": SECOND, "rest": MUTED}
    xg = lambda v: L + v / 60.0 * (R - L)

    ax.text(L, 84.5, "SHARE OF GLOBAL OPPORTUNITY — SOLID = LOWER BOUND, TINT = UPPER",
            family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")
    ybs = [74.5, 63.5, 52.5, 41.5, 30.5]
    for (country, tag, lo, hi, byline, emph), yb in zip(rows, ybs):
        col = barcol[emph]
        name_fs = 11 if emph == "primary" else 9.5
        ax.text(L, yb + 5.4, country, family=SERIF, fontsize=name_fs, color=INK, fontweight="bold", va="center")
        name_w = len(country) * (1.05 if emph == "primary" else 0.92)
        ax.text(L + name_w + 2.0, yb + 5.3, tag, family=SANS, fontsize=7.3,
                color=tagcol[emph], fontweight="bold", va="center")
        ax.add_patch(Rectangle((L, yb), xg(lo) - L, 3.2, facecolor=col, edgecolor="none", zorder=3))
        ax.add_patch(Rectangle((xg(lo), yb), xg(hi) - xg(lo), 3.2, facecolor=col, alpha=0.4, edgecolor="none", zorder=3))
        ax.text(xg(hi) + 1.0, yb + 1.6, f"{lo:g}–{hi:g}%", family=SANS, fontsize=8.5,
                color=INK, fontweight="bold", va="center")
        ax.text(L, yb - 2.4, byline, family=SANS, fontsize=7.3, color=SECOND, style="italic", va="center")

    # optional aside filling the right whitespace under the Chile bar
    if aside:
        a_label, a_val, a_caps = aside
        ax.plot([62, 62], [30, 56], color=HAIR, lw=0.8)
        AX = 65.5
        ax.text(AX, 53.5, a_label, family=SANS, fontsize=7.8, color=MUTED, fontweight="bold", va="center")
        ax.text(AX, 47.5, a_val, family=SERIF, fontsize=22, color=INK, va="center")
        for j, cap in enumerate(a_caps):
            ax.text(AX, 42.4 - j*2.4, cap, family=SANS, fontsize=7.5, color=SECOND, va="center")

    # takeaway strip
    t_label, t_head, t_support = takeaway
    node(9, 6.5, 82, 13.5, "#eef0f0", edge=SLATE_LT, lw=0.9)
    ax.plot([11, 11], [8.3, 18.2], color=SLATE, lw=2.4, solid_capstyle="butt", zorder=4)
    ax.text(13, 17.2, t_label, family=SANS, fontsize=8, color=SLATE, fontweight="bold", va="center")
    ax.text(13, 13.9, t_head, family=SERIF, fontsize=10.5, color=INK, va="center")
    for j, line in enumerate(t_support):
        ax.text(13, 10.8 - j*2.5, line, family=SANS, fontsize=7.8, color=SECOND, style="italic", va="center")

    fig.text(0.965, 0.02, "Sources: Valyu Deep Research · ICSG directory · Industrial Info",
             family=SANS, fontsize=6.8, color=MUTED, ha="right")
    return fig


# =============================================================================
#  14 · Geographic hourglass — hub & satellites, drawn to scale
#  (alternative presentation of the geo_opportunity data)
# =============================================================================
def geo_hourglass(bubbles, stat_line, takeaway):
    """bubbles  : five (country, TAG, lo %, hi %, descriptor, emphasis) — first is the
               hub (Chile); the rest are satellites strung on the proof axis.
               Circle AREA is to scale: solid = lower bound, dashed ring = upper.
    stat_line: one centred serif line under the bubbles (e.g. the Chile+Peru sum).
    takeaway : (LABEL, headline, [support lines])."""
    FW, FH = 9.2, 6.4
    fig = plt.figure(figsize=(FW, FH))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
    L, R = 5.5, 94.5

    def node(x0, y0, w, h, face, edge=HAIR, lw=0.8):
        ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0,rounding_size=1.4",
                     facecolor=face, edgecolor=edge, lw=lw, zorder=3, mutation_aspect=0.6))

    # header
    _masthead(fig, "DEEP DIVE · WHERE THE MONEY FLOWS", "The geographic hourglass",
              "One hub, four satellites — the market, drawn to scale")

    ax.text(L, 86.5, "SHARE OF GLOBAL OPPORTUNITY — AREA TO SCALE · SOLID = LOWER BOUND, DASHED RING = UPPER",
            family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")

    # bubble panel (true circles: y-range derived from the axes' physical aspect)
    bx, by, bw, bh = 0.03, 0.275, 0.94, 0.55
    axb = fig.add_axes([bx, by, bw, bh]); axb.set_facecolor("none"); axb.axis("off")
    YB = 100 * (bh * FH) / (bw * FW)
    axb.set_xlim(0, 100); axb.set_ylim(0, YB)
    yc, K = 16.5, 2.15
    xs = [18, 46, 65.5, 81, 93.5]
    modes = ["hub", "above", "below", "above", "below"]
    fill = {"primary": ACCENT, "second": SLATE, "rest": SLATE_LT}

    # the proof axis: a string through every bead, arrowhead outward
    axb.plot([xs[0], 96.3], [yc, yc], color=HAIR, lw=1.0, zorder=1)
    axb.add_patch(Polygon([(96.3, yc + 0.9), (96.3, yc - 0.9), (98.4, yc)], closed=True,
                          facecolor=MUTED, edgecolor="none", zorder=2))
    axb.text(98.4, 24.5, "proof travels outward", family=SANS, fontsize=7, color=MUTED,
             style="italic", ha="right", va="center")

    for (country, tag, lo, hi, desc, emph), xc, mode in zip(bubbles, xs, modes):
        col = fill[emph]
        r_lo, r_hi = K * np.sqrt(lo), K * np.sqrt(hi)
        axb.add_patch(Circle((xc, yc), r_lo, facecolor=col, edgecolor="none", zorder=3))
        axb.add_patch(Circle((xc, yc), r_hi, facecolor="none", edgecolor=col, lw=1.0,
                             ls=(0, (2.5, 2.5)), zorder=3))
        pct = f"{lo:g}–{hi:g}%"
        if mode == "hub":
            axb.text(xc, yc + 6.2, country.upper(), family=SANS, fontsize=11, color="#ffffff",
                     fontweight="bold", ha="center", va="center", zorder=5)
            axb.text(xc, yc + 1.0, pct, family=SERIF, fontsize=20, color="#ffffff",
                     ha="center", va="center", zorder=5)
            axb.text(xc, yc - 3.6, tag, family=SANS, fontsize=6.8, color="#ffffff",
                     fontweight="bold", ha="center", va="center", zorder=5)
            axb.text(xc, yc - 6.2, desc, family=SANS, fontsize=7, color="#ffffff",
                     style="italic", ha="center", va="center", zorder=5)
        else:
            tc = "#ffffff" if emph == "second" else INK
            axb.text(xc, yc, pct, family=SERIF, fontsize=9.5 if r_lo > 5 else 7.5, color=tc,
                     ha="center", va="center", zorder=5)
            rows = (33.8, 31.6, 29.5) if mode == "above" else (6.2, 4.1, 2.0)
            axb.text(xc, rows[0], country, family=SERIF, fontsize=9.5, color=INK,
                     fontweight="bold", ha="center", va="center")
            axb.text(xc, rows[1], tag, family=SANS, fontsize=6.8, color=MUTED,
                     fontweight="bold", ha="center", va="center")
            axb.text(xc, rows[2], desc, family=SANS, fontsize=7.2, color=SECOND,
                     style="italic", ha="center", va="center")

    ax.text(50, 24.3, stat_line, family=SERIF, fontsize=9.8, color=SECOND, style="italic",
            ha="center", va="center")

    # takeaway strip
    t_label, t_head, t_support = takeaway
    node(9, 6.5, 82, 13.5, "#eef0f0", edge=SLATE_LT, lw=0.9)
    ax.plot([11, 11], [8.3, 18.2], color=SLATE, lw=2.4, solid_capstyle="butt", zorder=4)
    ax.text(13, 17.2, t_label, family=SANS, fontsize=8, color=SLATE, fontweight="bold", va="center")
    ax.text(13, 13.9, t_head, family=SERIF, fontsize=10.5, color=INK, va="center")
    for j, line in enumerate(t_support):
        ax.text(13, 10.8 - j*2.5, line, family=SANS, fontsize=7.8, color=SECOND, style="italic", va="center")

    fig.text(0.965, 0.02, "Sources: Valyu Deep Research · ICSG · Industrial Info — area to scale; the ~9% long tail of other countries is not drawn",
             family=SANS, fontsize=6.8, color=MUTED, ha="right")
    return fig


# =============================================================================
#  15 · The real moat — a challenger's gauntlet of five walls
# =============================================================================
def moat_walls(walls, endpoints, takeaway):
    """walls    : five (num, name, [desc lines], STATUS, status_sub, kind);
               kind in {"held", "shared", "wild"} — shades the wall.
    endpoints: ((challenger_title, challenger_sub), (account_title, [account subs])).
    takeaway : (LABEL, headline, [support lines])."""
    fig = plt.figure(figsize=(9.2, 6.6))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
    L, R = 5.5, 94.5

    def node(x0, y0, w, h, face, edge=HAIR, lw=0.8):
        ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0,rounding_size=1.4",
                     facecolor=face, edgecolor=edge, lw=lw, zorder=3, mutation_aspect=0.6))

    # header
    fig.add_artist(plt.Line2D([0.055, 0.965], [0.970, 0.970], color=ACCENT, lw=2.4,
                              transform=fig.transFigure, clip_on=False))
    fig.text(0.055, 0.943, "CHILE", family=SERIF, fontsize=17, color=INK, fontweight="bold")
    fig.text(0.155, 0.946, "DEEP DIVE · THE REAL MOAT", family=SANS, fontsize=9.5,
             color=ACCENT, fontweight="bold", va="center")
    fig.text(0.055, 0.908, "The moat isn't the algorithm", family=SERIF, fontsize=13, color=INK)
    fig.text(0.965, 0.908, "Five walls between a challenger and the plant — and who already holds them",
             family=SERIF, fontsize=9.3, color=SECOND, style="italic", ha="right")

    ax.text(L, 86.5, "A CHALLENGER'S PATH TO THE ACCOUNT — SHADED WALLS ARE ALREADY HELD BY THE INCUMBENT",
            family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")

    # the path (drawn behind; walls interrupt it)
    ax.plot([7, 93], [61.5, 61.5], color=MUTED, lw=1.0, ls=(0, (3, 3)), zorder=1)

    (c_title, c_sub), (a_title, a_subs) = endpoints
    node(L, 55, 11.5, 13.5, "#eef0f0", edge=SLATE_LT, lw=0.9)
    ax.text(L + 5.75, 64.2, c_title, family=SANS, fontsize=7.2, color=INK, fontweight="bold",
            ha="center", va="center", zorder=5)
    ax.text(L + 5.75, 61.0, c_sub, family=SANS, fontsize=6.5, color=SECOND, style="italic",
            ha="center", va="center", zorder=5)
    node(85, 55, 9.5, 13.5, "#f7ecec", edge="#e6c9c9", lw=0.9)
    ax.text(89.75, 64.6, a_title, family=SANS, fontsize=7.2, color=INK, fontweight="bold",
            ha="center", va="center", zorder=5)
    for j, sub in enumerate(a_subs):
        ax.text(89.75, 61.4 - j*2.3, sub, family=SANS, fontsize=6.5, color=SECOND, style="italic",
                ha="center", va="center", zorder=5)

    face = {"held": "#e7ecec", "shared": PAPER, "wild": "#f7ecec"}
    edgec = {"held": SLATE_LT, "shared": HAIR, "wild": "#e6c9c9"}
    tagc = {"held": SLATE, "shared": SECOND, "wild": ACCENT}
    xcs = [25, 38, 51, 64, 77]
    for (num, name, desc, status, ssub, kind), xc in zip(walls, xcs):
        node(xc - 6, 42, 12, 36, face[kind], edge=edgec[kind], lw=0.9)
        ax.text(xc, 74.6, num, family=SANS, fontsize=7.5, color=ACCENT, fontweight="bold",
                ha="center", va="center", zorder=5)
        ax.text(xc, 71.3, name, family=SERIF, fontsize=8.5, color=INK, fontweight="bold",
                ha="center", va="center", zorder=5)
        for j, line in enumerate(desc):
            ax.text(xc, 66.6 - j*2.5, line, family=SANS, fontsize=6.6, color=SECOND,
                    ha="center", va="center", zorder=5)
        ax.plot([xc - 4, xc + 4], [53.6, 53.6], color=edgec[kind], lw=0.8, zorder=5)
        ax.text(xc, 50.6, status, family=SANS, fontsize=7, color=tagc[kind], fontweight="bold",
                ha="center", va="center", zorder=5)
        ax.text(xc, 47.6, ssub, family=SANS, fontsize=6.4, color=MUTED, style="italic",
                ha="center", va="center", zorder=5)

    # bridge line between the gauntlet and the read
    ax.text(50, 31.5, "For challengers, walls are cost. For the incumbent, walls are terrain.",
            family=SERIF, fontsize=10.2, color=INK, ha="center", va="center")

    # takeaway strip
    t_label, t_head, t_support = takeaway
    node(9, 6.5, 82, 13.5, "#eef0f0", edge=SLATE_LT, lw=0.9)
    ax.plot([11, 11], [8.3, 18.2], color=SLATE, lw=2.4, solid_capstyle="butt", zorder=4)
    ax.text(13, 17.2, t_label, family=SANS, fontsize=8, color=SLATE, fontweight="bold", va="center")
    ax.text(13, 13.9, t_head, family=SERIF, fontsize=10.5, color=INK, va="center")
    for j, line in enumerate(t_support):
        ax.text(13, 10.8 - j*2.5, line, family=SANS, fontsize=7.8, color=SECOND, style="italic", va="center")

    fig.text(0.965, 0.016, "Source: Valyu Deep Research — moat framework per section V; wall status is this report's assessment",
             family=SANS, fontsize=6.8, color=MUTED, ha="right")
    return fig


# =============================================================================
#  16 · The moat as a core sample — strata ranked by time-to-replicate
#  (agnostic re-imagining of the moat_walls info)
# =============================================================================
def moat_core(surface, strata, bedrock, evidence, takeaway, deck=False):
    """surface : (label, tag) — the technology layer, explicitly NOT a moat.
    strata  : four (name, desc, TIME TAG), shallow to deep; fills darken with depth.
    bedrock : (name, desc, TAG) — the operators' own build option, the market's floor.
    evidence: list of (y, heading, [lines]) blocks for the right-hand panel.
    takeaway: (LABEL, headline, [support lines]).
    deck    : True renders a wide 16:9 canvas for slide decks."""
    fig = plt.figure(figsize=(12.8, 6.55) if deck else (9.2, 7.2))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
    L, R = 5.5, 94.5
    BL, BR = 8, 58

    def node(x0, y0, w, h, face, edge=HAIR, lw=0.8):
        ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0,rounding_size=1.4",
                     facecolor=face, edgecolor=edge, lw=lw, zorder=3, mutation_aspect=0.6))

    _masthead(fig, "DEEP DIVE · THE REAL MOAT", "The moat isn't the algorithm",
              "The market's defenses, read like a core sample — deeper = slower to replicate",
              x0=0.035 if deck else 0.055, hl_in=0.58)

    ax.text(L, 89.0, "THE MOAT AS A CORE SAMPLE — DEPTH = TIME A RIVAL NEEDS TO REPLICATE",
            family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")

    # surface layer — technology, explicitly not a moat
    s_label, s_tag = surface
    ax.add_patch(Rectangle((BL, 81), BR - BL, 5, facecolor=PAPER, edgecolor=HAIR,
                           lw=0.8, hatch="////", zorder=3))
    ax.text(BL + 1.5, 83.5, s_label, family=SANS, fontsize=8, color=SECOND,
            fontweight="bold", va="center", zorder=5)
    ax.text(BR - 1.5, 83.5, s_tag, family=SANS, fontsize=7.2, color=ACCENT,
            fontweight="bold", va="center", ha="right", zorder=5)

    # strata — darkening with depth
    fills = [SLATE_LT, "#6d8894", SLATE, "#33505d"]
    tops = [81, 71, 61, 51]
    for (name, desc, ttag), top, fillc in zip(strata, tops, fills):
        tc = _ink_on(fillc)
        sub = SECOND if tc == INK else "#e8e6e1"
        ax.add_patch(Rectangle((BL, top - 10), BR - BL, 10, facecolor=fillc, edgecolor="none", zorder=3))
        ax.text(BL + 1.5, top - 3.0, name, family=SERIF, fontsize=10, color=tc,
                fontweight="bold", va="center", zorder=5)
        ax.text(BL + 1.5, top - 6.4, desc, family=SANS, fontsize=7.3, color=sub,
                style="italic", va="center", zorder=5)
        ax.text(BR - 1.5, top - 3.0, ttag, family=SANS, fontsize=7, color=tc,
                fontweight="bold", va="center", ha="right", zorder=5)

    # bedrock
    b_name, b_desc, b_tag = bedrock
    ax.add_patch(Rectangle((BL, 31), BR - BL, 10, facecolor=INK, edgecolor="none", zorder=3))
    ax.text(BL + 1.5, 38.0, b_name, family=SERIF, fontsize=10, color="#ffffff",
            fontweight="bold", va="center", zorder=5)
    ax.text(BL + 1.5, 34.6, b_desc, family=SANS, fontsize=7.3, color="#cfccc4",
            style="italic", va="center", zorder=5)
    ax.text(BR - 1.5, 38.0, b_tag, family=SANS, fontsize=7, color="#ffffff",
            fontweight="bold", va="center", ha="right", zorder=5)

    # depth axis
    ax.plot([60.5, 60.5], [86, 32], color=MUTED, lw=1.0, zorder=2)
    ax.add_patch(Polygon([(59.7, 32), (61.3, 32), (60.5, 29.9)], closed=True,
                         facecolor=MUTED, edgecolor="none", zorder=2))
    ax.text(62.8, 58.5, "TIME TO REPLICATE", family=SANS, fontsize=7, color=MUTED,
            fontweight="bold", rotation=270, va="center", ha="center")

    # field-evidence panel
    ax.text(67, 84.5, "FIELD EVIDENCE", family=SANS, fontsize=8, color=MUTED,
            fontweight="bold", va="center")
    for y, heading, lines in evidence:
        ax.text(67, y, heading, family=SANS, fontsize=7.5, color=INK, fontweight="bold", va="center")
        for j, line in enumerate(lines):
            ax.text(67, y - 2.4 - j*2.2, line, family=SANS, fontsize=7.1, color=SECOND, va="center")

    # takeaway strip
    t_label, t_head, t_support = takeaway
    node(9, 9, 82, 13.5, "#eef0f0", edge=SLATE_LT, lw=0.9)
    ax.plot([11, 11], [10.8, 20.7], color=SLATE, lw=2.4, solid_capstyle="butt", zorder=4)
    ax.text(13, 19.7, t_label, family=SANS, fontsize=8, color=SLATE, fontweight="bold", va="center")
    ax.text(13, 16.4, t_head, family=SERIF, fontsize=10.5, color=INK, va="center")
    for j, line in enumerate(t_support):
        ax.text(13, 13.3 - j*2.5, line, family=SANS, fontsize=7.8, color=SECOND, style="italic", va="center")

    fig.text(0.965, 0.016, "Source: Valyu Deep Research, section V — depth ordering is this report's reading of the replication times",
             family=SANS, fontsize=6.8, color=MUTED, ha="right")
    return fig


# =============================================================================
#  17 · Closing recommendations — the whole report, reduced to three moves
# =============================================================================
def closing_recommendations(recs, closing, deck=False):
    """recs   : three (num, title, [bullets], anchor_value, [anchor caption lines]).
    closing: (LABEL, headline, [support lines]) for the final strip.
    deck   : True renders a wide 16:9 canvas for slide decks."""
    fig = plt.figure(figsize=(12.8, 6.55) if deck else (9.2, 6.8))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
    L, R = 5.5, 94.5

    def node(x0, y0, w, h, face, edge=HAIR, lw=0.8):
        ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0,rounding_size=1.4",
                     facecolor=face, edgecolor=edge, lw=lw, zorder=3, mutation_aspect=0.6))

    # header
    _masthead(fig, "CONCLUSIONS · NEXT STEPS", "Where the money actually flows",
              "The whole report, reduced to three moves",
              x0=0.035 if deck else 0.055, hl_in=0.62)

    ax.text(L, 88.3, "THREE RECOMMENDATIONS", family=SANS, fontsize=8, color=MUTED,
            fontweight="bold", va="center")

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

    # closing strip
    c_label, c_head, c_support = closing
    node(9, 6.5, 82, 13.5, "#eef0f0", edge=SLATE_LT, lw=0.9)
    ax.plot([11, 11], [8.3, 18.2], color=SLATE, lw=2.4, solid_capstyle="butt", zorder=4)
    ax.text(13, 17.2, c_label, family=SANS, fontsize=8, color=SLATE, fontweight="bold", va="center")
    ax.text(13, 13.9, c_head, family=SERIF, fontsize=10.5, color=INK, va="center")
    for j, line in enumerate(c_support):
        ax.text(13, 10.8 - j*2.5, line, family=SANS, fontsize=7.8, color=SECOND, style="italic", va="center")

    fig.text(0.965, 0.016, "Source: Valyu Deep Research, section VI — conclusions restated as next steps",
             family=SANS, fontsize=6.8, color=MUTED, ha="right")
    return fig


# =============================================================================
#  18 · Mining deep-dive — WIDE 16:9 deck version
#  Same content as mining_deepdive, re-laid-out into two symmetric halves so it
#  fills a landscape slide. Used by the .pptx deck build.
# =============================================================================
def mining_deepdive_deck(price_path):
    """Wide (16:9) deck rendering of the mining deep-dive. price_path: [(year, $/lb)]."""
    fig = plt.figure(figsize=(12.8, 6.55))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
    L, R = 4.5, 95.5

    def kpi(x, y, value, label, caption, val_fs=15, val_color=INK):
        ax.text(x, y + 3.2, label.upper(), fontsize=7.4, color=MUTED, fontweight="bold", family=SANS, va="center")
        ax.text(x, y, value, fontsize=val_fs, color=val_color, family=SERIF, va="center")
        if caption:
            ax.text(x, y - 3.0, caption, fontsize=7.2, color=SECOND, family=SANS, style="italic", va="center")

    def share_bar(x0, x1, y, h, segments):
        ax.add_patch(Rectangle((x0, y), x1 - x0, h, facecolor=SLATE_LT, alpha=0.35, edgecolor="none", zorder=2))
        cx = x0
        for frac, color in segments:
            w = (x1 - x0) * frac
            ax.add_patch(Rectangle((cx, y), max(w - 0.25, 0), h, facecolor=color, edgecolor="none", zorder=3))
            cx += w

    def legend(x, y, sw_col, txt, tcol):
        ax.add_patch(Rectangle((x, y - 0.7), 0.85, 1.35, facecolor=sw_col, edgecolor="none", zorder=4))
        ax.text(x + 1.6, y, txt, fontsize=7.0, color=tcol, family=SANS, va="center")

    # header
    _masthead(fig, "DEEP DIVE · MINING", "Everything flows from copper",
              "Price, production and policy — one variable moves the economy", x0=0.035)

    # context strip
    ax.text(L, 76.5, "MINING IN THE ECONOMY", fontsize=8, color=MUTED, fontweight="bold", family=SANS, va="center")
    ctx = [("12–14%", "of GDP (direct · ~20% incl. indirect)"),
           ("57–60%", "of total exports"),
           ("$83.2B", "FDI pipeline · 2024–33 (COCHILCO)")]
    for (val, cap), x in zip(ctx, [L, 40, 72]):
        ax.text(x, 72.5, val, fontsize=15, color=SECOND, family=SERIF, va="center")
        ax.text(x, 69.3, cap, fontsize=7.4, color=MUTED, family=SANS, va="center")
    for xd in (37, 69):
        ax.plot([xd, xd], [69, 75], color=HAIR, lw=0.8)
    ax.plot([L, R], [66.5, 66.5], color=HAIR, lw=0.8)

    # ---- COPPER half (x 4.5..49) ----
    ax.text(L, 63.0, "COPPER", fontsize=13, color=ACCENT, fontweight="bold", family=SERIF, va="center")
    ax.plot([L, L + 3.2], [60.8, 60.8], color=ACCENT, lw=2.2, solid_capstyle="butt")
    ax.text(L + 15, 63.0, "#1 producer worldwide", fontsize=8.5, color=SECOND, family=SANS, style="italic", va="center")
    # share block
    ax.text(L, 56.5, "GLOBAL SHARE OF OUTPUT", fontsize=7.4, color=MUTED, fontweight="bold", family=SANS, va="center")
    ax.text(L, 48.5, "24%", fontsize=40, color=ACCENT, family=SERIF, fontweight="bold", va="center")
    ax.text(L + 17, 51.0, "#1", fontsize=13, color=INK, family=SERIF, fontweight="bold", va="center")
    ax.text(L + 17, 47.0, "of world\ncopper output", fontsize=7.6, color=SECOND, family=SANS, va="center", linespacing=1.3)
    share_bar(L, 26, 40.5, 3.0, [(0.24, ACCENT), (0.14, MUTED)])
    legend(L, 37.0, ACCENT, "Chile 24% (#1)", INK)
    legend(L, 34.2, MUTED, "DR Congo 14% (#2)", SECOND)
    # KPI block
    kpi(29, 55.0, "5.4M t", "Copper production 2025", "−1.6% YoY vs 2024", val_fs=15)
    kpi(29, 45.5, "~$50B", "Copper export value", "≈ 50% of all exports", val_fs=15)
    ax.text(29, 40.5, "COPPER PRICE  ·  $/lb, 2026 spot", fontsize=7.2, color=MUTED, fontweight="bold", family=SANS, va="center")
    axp = fig.add_axes([0.29, 0.275, 0.20, 0.105]); axp.set_facecolor("none")
    yrs = [p[0] for p in price_path]; px = [p[1] for p in price_path]; xs = np.arange(len(price_path))
    axp.plot(xs, px, color=ACCENT, lw=2, zorder=3, solid_capstyle="round")
    axp.scatter(xs, px, s=24, color=ACCENT, zorder=4, edgecolor=PAPER, linewidth=1.4)
    for i, p in enumerate(px):
        axp.annotate(f"${p:.2f}", (xs[i], px[i]), textcoords="offset points", xytext=(0, 6),
                     ha="center", fontsize=7.2, color=INK, fontweight="bold", family=SANS)
    axp.set_xlim(-0.4, len(price_path) - 0.6); axp.set_ylim(min(px) - 0.6, max(px) + 1.1)
    axp.set_xticks(xs); axp.set_xticklabels(yrs, fontsize=7.0, color=SECOND)
    axp.set_yticks([]); axp.grid(False)
    for s in ("top", "right", "left"):
        axp.spines[s].set_visible(False)
    axp.spines["bottom"].set_color(HAIR); axp.tick_params(length=0)

    # divider
    ax.plot([50.5, 50.5], [30, 64], color=HAIR, lw=0.8)

    # ---- LITHIUM half (x 52..95.5) ----
    LX = 52.5
    ax.text(LX, 63.0, "LITHIUM", fontsize=11, color=SLATE, fontweight="bold", family=SERIF, va="center")
    ax.plot([LX, LX + 2.8], [60.9, 60.9], color=SLATE, lw=2.0, solid_capstyle="butt")
    ax.text(LX + 12, 63.0, "the emerging story", fontsize=8, color=SECOND, family=SANS, style="italic", va="center")
    # share block
    ax.text(LX, 56.5, "GLOBAL SHARE OF OUTPUT", fontsize=7.4, color=MUTED, fontweight="bold", family=SANS, va="center")
    ax.text(LX, 49.0, "27%", fontsize=28, color=SLATE, family=SERIF, fontweight="bold", va="center")
    ax.text(LX + 12, 51.0, "#2", fontsize=11, color=INK, family=SERIF, fontweight="bold", va="center")
    ax.text(LX + 12, 47.7, "of world output", fontsize=7.6, color=SECOND, family=SANS, va="center")
    share_bar(LX, 73, 40.5, 2.6, [(0.27, SLATE), (0.37, MUTED)])
    legend(LX, 37.0, SLATE, "Chile 27% (#2)", INK)
    legend(LX, 34.2, MUTED, "Australia 37% (#1)", SECOND)
    # lithium world-reserves figure removed — not a settled statistic
    # KPI block
    kpi(77, 55.0, "49,000 MT", "Production 2024", "+10.6% YoY", val_fs=13, val_color=SECOND)
    kpi(77, 45.5, "$2.9B", "Export value", "China takes 71%", val_fs=13, val_color=SECOND)
    kpi(77, 36.0, "~$14,000", "Carbonate / MT", "battery grade", val_fs=13, val_color=SECOND)

    # ---- bottom: export comparison + operators ----
    ax.text(L, 24.6, "EXPORT VALUE — COPPER STILL DWARFS LITHIUM", fontsize=7.6, color=MUTED, fontweight="bold", family=SANS, va="center")
    ax.add_patch(Rectangle((L, 19.8), (R - L), 2.5, facecolor=ACCENT, edgecolor="none", zorder=3))
    ax.text(R - 0.8, 21.05, "Copper  $50B", fontsize=8, color="#ffffff", family=SANS, fontweight="bold", ha="right", va="center")
    ax.add_patch(Rectangle((L, 16.2), (R - L) * (2.9 / 50), 2.5, facecolor=SLATE, edgecolor="none", zorder=3))
    ax.text(L + (R - L) * (2.9 / 50) + 1.5, 17.45, "Lithium  $2.9B  (17× smaller)", fontsize=8, color=SECOND, family=SANS, va="center")
    ax.plot([L, R], [12.8, 12.8], color=HAIR, lw=0.8)
    ax.text(L, 9.8, "KEY OPERATORS", fontsize=7.4, color=MUTED, fontweight="bold", family=SANS, va="center")
    ax.text(L + 13, 9.8, "Codelco (state) · BHP/Escondida · Anglo American · Antofagasta · Collahuasi · SQM · Albemarle",
            fontsize=7.8, color=SECOND, family=SANS, va="center")
    ax.text(L, 6.0, "Royalty (2024): 8–26% on RIOMA + 1% ad valorem; max effective ~46.5%.",
            fontsize=7.4, color=MUTED, family=SANS, va="center")
    fig.text(0.965, 0.028, "Sources: illustrative; 2025 output Cochilco, shares USGS/INN, copper spot metalcharts/TradingEconomics (Jul 2026)",
             family=SANS, fontsize=6.6, color=MUTED, ha="right")
    return fig


# =============================================================================
#  19 · Executive summary — the thesis in one page (deck-only exhibit)
# =============================================================================
def thesis_onepager(context, view_lines, moves, evidence, limit, verdict,
                    moves_label="THREE MOVES"):
    """context    : two framing lines (what the briefing does), pre-wrapped.
    view_lines : the central view — hedged, pre-wrapped into lines.
    moves      : three (num, name, sub) — named, not explained.
    evidence   : one line on the evidence base.
    limit      : one line on its main limitation.
    verdict    : the single closing line."""
    fig = plt.figure(figsize=(12.8, 6.55))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
    L, R = 4.5, 95.5

    def node(x0, y0, w, h, face, edge=HAIR, lw=0.8):
        ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0,rounding_size=1.4",
                     facecolor=face, edgecolor=edge, lw=lw, zorder=3, mutation_aspect=0.6))

    _masthead(fig, "EXECUTIVE SUMMARY", "The one-page view", x0=0.035, hl_in=0.66)

    # framing — what this briefing does
    for j, line in enumerate(context):
        ax.text(L, 83.0 - j * 3.4, line, family=SERIF, fontsize=10.5, color=SECOND, va="center")
    ax.plot([L, R], [75.5, 75.5], color=HAIR, lw=0.8)

    # the central view — hedged hero statement
    ax.text(L, 72.0, "WHAT THE EVIDENCE SUGGESTS", family=SANS, fontsize=8, color=ACCENT, fontweight="bold", va="center")
    ax.plot([L, L + 2.4], [69.6, 69.6], color=ACCENT, lw=2.2, solid_capstyle="butt")
    for j, line in enumerate(view_lines):
        ax.text(L, 65.4 - j * 4.3, line, family=SERIF, fontsize=14.5, color=INK, va="center")
    ax.plot([L, R], [48.5, 48.5], color=HAIR, lw=0.8)

    # three moves
    ax.text(L, 45.0, moves_label, family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")
    colw = (R - L) / 3.0
    for i, (num, name, sub) in enumerate(moves):
        x = L + i * colw
        if i > 0:
            ax.plot([x - 3.0, x - 3.0], [27.5, 41.5], color=HAIR, lw=0.8)
        ax.text(x, 40.0, num, family=SERIF, fontsize=17, color=SLATE_LT, fontweight="bold", va="center")
        ax.text(x + 5.2, 40.4, name, family=SERIF, fontsize=12, color=INK, fontweight="bold", va="center")
        ax.text(x, 34.0, sub, family=SANS, fontsize=8.2, color=SECOND, va="center")
    ax.plot([L, R], [24.5, 24.5], color=HAIR, lw=0.8)

    # evidence base & limits
    ax.text(L, 21.2, "EVIDENCE BASE & LIMITS", family=SANS, fontsize=8, color=MUTED, fontweight="bold", va="center")
    ax.text(L, 17.4, evidence, family=SANS, fontsize=8.4, color=SECOND, va="center")
    ax.text(L, 14.3, limit, family=SANS, fontsize=8.4, color=SECOND, style="italic", va="center")

    # verdict strip
    node(L - 0.5, 2.5, (R - L) + 1.0, 8.0, "#f7ecec", edge="#e6c9c9", lw=0.9)
    ax.plot([L + 1.5, L + 1.5], [3.6, 9.4], color=ACCENT, lw=2.4, solid_capstyle="butt", zorder=4)
    ax.text(L + 3.4, 8.1, "ON BALANCE", family=SANS, fontsize=8, color=ACCENT, fontweight="bold", va="center")
    ax.text(L + 3.4, 5.0, verdict, family=SERIF, fontsize=10.5, color=INK, va="center")

    fig.text(0.965, 0.008, "Executive summary · Valyu Deep Research + first-hand mining-industry experience",
             family=SANS, fontsize=6.8, color=MUTED, ha="right")
    return fig


# =============================================================================
#  20 · The economics — capturable share & payback (deck-only exhibit)
# =============================================================================
def capture_economics(funnel, build, takeaway):
    """funnel  : three (label, sublabel, value_text, midpoint, color, note) rows,
               TAM -> SAM -> SOM; midpoint sets the bar width.
    build   : list of (value, LABEL, caption) KPI rows for the right panel.
    takeaway: (LABEL, headline, [support lines]) closing strip."""
    fig = plt.figure(figsize=(12.8, 6.55))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
    L, R = 4.5, 95.5

    def node(x0, y0, w, h, face, edge=HAIR, lw=0.8):
        ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0,rounding_size=1.4",
                     facecolor=face, edgecolor=edge, lw=lw, zorder=3, mutation_aspect=0.6))

    _masthead(fig, "DEEP DIVE · THE ECONOMICS", "What a committed player actually captures",
              "From TAM to a number you can underwrite — capturable share, cost and payback",
              x0=0.035, hl_in=0.62)

    # left — the capturable-share funnel (descending bars)
    ax.text(L, 79.5, "FROM TAM TO WHAT ONE PLAYER CAPTURES  ·  $, ILLUSTRATIVE", family=SANS,
            fontsize=8, color=MUTED, fontweight="bold", va="center")
    maxmid = max(r[3] for r in funnel)
    BW = 42.0
    ytop = [69, 53, 37]
    for (label, sub, vtext, mid, col, note), yb in zip(funnel, ytop):
        w = BW * mid / maxmid
        ax.text(L, yb + 6.4, label, family=SANS, fontsize=8.3, color=INK, fontweight="bold", va="center")
        ax.text(L, yb + 3.9, sub, family=SANS, fontsize=7.4, color=MUTED, style="italic", va="center")
        ax.add_patch(Rectangle((L, yb - 3.0), w, 5.0, facecolor=col, edgecolor="none", zorder=3))
        ax.text(L + w + 1.8, yb - 0.5, vtext, family=SERIF, fontsize=14.5, color=INK, va="center", zorder=5)
        if note:
            ax.text(L, yb - 5.6, note, family=SANS, fontsize=7.4, color=SECOND, style="italic", va="center")

    # divider
    ax.plot([59.5, 59.5], [12, 82], color=HAIR, lw=0.8)

    # right — the build & the payback
    RX = 63.0
    ax.text(RX, 79.5, "THE BUILD & THE PAYBACK", family=SANS, fontsize=8, color=ACCENT, fontweight="bold", va="center")
    for (val, lab, cap), yb in zip(build, [70, 56, 42]):
        ax.text(RX, yb + 4.2, lab, family=SANS, fontsize=7.6, color=MUTED, fontweight="bold", va="center")
        ax.text(RX, yb, val, family=SERIF, fontsize=21, color=INK, va="center")
        ax.text(RX, yb - 3.6, cap, family=SANS, fontsize=7.6, color=SECOND, style="italic", va="center")
    node(RX, 26, 33, 8.5, "#eef0f0", edge=SLATE_LT, lw=0.9)
    ax.text(RX + 1.8, 31.6, "THE UNLOCK", family=SANS, fontsize=7.4, color=SLATE, fontweight="bold", va="center")
    ax.text(RX + 1.8, 28.4, "the first flagship reference site pays for the rest", family=SANS,
            fontsize=8.2, color=INK, style="italic", va="center")

    # takeaway strip
    t_label, t_head, t_support = takeaway
    node(L - 0.3, 3.0, (R - L) + 0.6, 13.0, "#eef0f0", edge=SLATE_LT, lw=0.9)
    ax.plot([L + 1.4, L + 1.4], [4.6, 14.4], color=SLATE, lw=2.4, solid_capstyle="butt", zorder=4)
    ax.text(L + 3.2, 13.5, t_label, family=SANS, fontsize=8, color=SLATE, fontweight="bold", va="center")
    ax.text(L + 3.2, 10.4, t_head, family=SERIF, fontsize=10.5, color=INK, va="center")
    for j, line in enumerate(t_support):
        ax.text(L + 3.2, 7.5 - j * 2.5, line, family=SANS, fontsize=7.8, color=SECOND, style="italic", va="center")

    fig.text(0.965, 0.008, "Illustrative economics — capturable share and payback are the author's estimates, not analyst-reported",
             family=SANS, fontsize=6.8, color=MUTED, ha="right")
    return fig


# =============================================================================
#  21 · The bear case, answered — steelman + rebuttal (deck-only exhibit)
# =============================================================================
def counter_case(claim, bear, bull, verdict):
    """claim  : the load-bearing claim being stressed (one line).
    bear   : list of (title, [lines]) — the opposing reads, stated fairly.
    bull   : list of (title, [lines]) — the rebuttals, matched 1:1 to bear.
    verdict: (headline, [support lines]) closing strip."""
    fig = plt.figure(figsize=(12.8, 6.55))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
    L, R = 4.5, 95.5

    def node(x0, y0, w, h, face, edge=HAIR, lw=0.8):
        ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0,rounding_size=1.4",
                     facecolor=face, edgecolor=edge, lw=lw, zorder=3, mutation_aspect=0.6))

    _masthead(fig, "DEEP DIVE · STRESS TEST", "The bear case, answered",
              "The deck's weakest point, named once — then rebutted", x0=0.035, hl_in=0.62)

    # the claim under test
    node(L - 0.3, 74.5, (R - L) + 0.6, 8.5, "#f7ecec", edge="#e6c9c9", lw=0.9)
    ax.text(L + 2.0, 80.3, "THE LOAD-BEARING CLAIM", family=SANS, fontsize=7.6, color=ACCENT, fontweight="bold", va="center")
    ax.text(L + 2.0, 77.0, claim, family=SERIF, fontsize=11, color=INK, va="center")

    xmid = (L + R) / 2.0
    # column headers
    ax.text(L, 69.0, "THE BEAR CASE", family=SANS, fontsize=8.5, color=SECOND, fontweight="bold", va="center")
    ax.text(L + 11, 69.0, "— read it against yourself", family=SANS, fontsize=7.6, color=MUTED, style="italic", va="center")
    ax.text(xmid + 3.0, 69.0, "THE REBUTTAL", family=SANS, fontsize=8.5, color=ACCENT, fontweight="bold", va="center")
    ax.text(xmid + 16.5, 69.0, "— why the attach still wins", family=SANS, fontsize=7.6, color=MUTED, style="italic", va="center")
    ax.plot([xmid, xmid], [20, 66.5], color=HAIR, lw=0.8)

    ytop = [63.5, 44.0]
    for (btitle, blines), (gtitle, glines), yb in zip(bear, bull, ytop):
        # bear (left)
        ax.plot([L, L + 2.6], [yb, yb], color=SECOND, lw=2.2, solid_capstyle="butt")
        ax.text(L, yb - 3.0, btitle, family=SERIF, fontsize=10.5, color=INK, fontweight="bold", va="center")
        for j, ln in enumerate(blines):
            ax.text(L, yb - 6.6 - j * 2.6, ln, family=SANS, fontsize=7.9, color=SECOND, va="center")
        # bull (right)
        ax.plot([xmid + 3.0, xmid + 5.6], [yb, yb], color=ACCENT, lw=2.4, solid_capstyle="butt")
        ax.text(xmid + 3.0, yb - 3.0, gtitle, family=SERIF, fontsize=10.5, color=INK, fontweight="bold", va="center")
        for j, ln in enumerate(glines):
            ax.text(xmid + 3.0, yb - 6.6 - j * 2.6, ln, family=SANS, fontsize=7.9, color=SECOND, va="center")

    # verdict strip
    v_head, v_support = verdict
    node(L - 0.3, 3.0, (R - L) + 0.6, 13.0, "#eef0f0", edge=SLATE_LT, lw=0.9)
    ax.plot([L + 1.4, L + 1.4], [4.6, 14.4], color=SLATE, lw=2.4, solid_capstyle="butt", zorder=4)
    ax.text(L + 3.2, 13.5, "THE VERDICT", family=SANS, fontsize=8, color=SLATE, fontweight="bold", va="center")
    ax.text(L + 3.2, 10.4, v_head, family=SERIF, fontsize=10.5, color=INK, va="center")
    for j, line in enumerate(v_support):
        ax.text(L + 3.2, 7.5 - j * 2.5, line, family=SANS, fontsize=7.8, color=SECOND, style="italic", va="center")

    fig.text(0.965, 0.008, "Counter-case per Valyu Deep Research §III–V; in-house evidence: Anglo American IROC (Mine Magazine, Oct 2024)",
             family=SANS, fontsize=6.8, color=MUTED, ha="right")
    return fig
