#!/usr/bin/env python3
"""Executive-management cut of the v4 market briefing (Pablo Campos, 30 min).

The v4 narrative curated to ~20 minutes: cover, one-page view, roadmap, twelve
exhibits at traditional sizes, a reworked closing ("three reads"), a discussion
slide, and a backup section for the Q&A half. Three exhibits are exec-only
redesigns from src/chile_kpis_exec.py (our position · market context · moat).

Output: deck/Chile-Copper-Concentrator-Analytics-Exec.pptx
"""
import json, os, re, sys, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, "src")

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import chile_kpis_helpers as H
from chile_kpis_helpers import *          # builders + palette constants
H.apply_theme()
import chile_kpis_exec as X

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from PIL import Image

ROOT   = "/Users/nicolasnn/Training (study)/code/chile-kpis"
NB     = json.load(open(os.path.join(ROOT, "src/main_notebook.ipynb")))
ASSETS = os.path.join(ROOT, "deck/assets_exec"); os.makedirs(ASSETS, exist_ok=True)

# ---------------------------------------------------------------- render figures
_DECKIFY = ("margin_crisis_tree", "capital_pipeline")   # tall figures -> wide deck layout

ns = {"np": np, "plt": plt}
ns.update({k: getattr(H, k) for k in dir(H) if not k.startswith("_")})
plt.show = lambda *a, **k: None

figs = {}          # builder name -> png path
for i, c in enumerate(NB["cells"]):
    if c["cell_type"] != "code" or i == 0:
        continue
    src = "".join(c["source"])
    if not src.strip() or "import chile_kpis_helpers" in src:
        continue
    m = re.search(r"\bfig\s*=\s*(\w+)\(", src)
    if not m:                                   # pure data cell
        exec(compile(src, f"cell{i}", "exec"), ns)
        continue
    builder = m.group(1)
    render_as = "mining_deepdive_deck" if builder == "mining_deepdive" else builder
    if builder in _DECKIFY:
        ns[builder] = (lambda f: (lambda *a, **k: f(*a, **{**k, "deck": True})))(getattr(H, builder))
    exec(compile(src, f"cell{i}", "exec"), ns)
    fig = ns["fig"]
    if builder == "mining_deepdive":
        plt.close(fig)
        fig = H.mining_deepdive_deck(ns["copper_price"])
    path = os.path.join(ASSETS, f"{render_as}.png")
    fig.savefig(path, dpi=200, facecolor=PAPER)
    plt.close(fig)
    figs[render_as] = path
    if builder in _DECKIFY:
        ns[builder] = getattr(H, builder)
print(f"rendered {len(figs)} notebook figures")

def _render(fig, name):
    p = os.path.join(ASSETS, f"{name}.png")
    fig.savefig(p, dpi=200, facecolor=PAPER); plt.close(fig)
    figs[name] = p

# exec-only redesigns
_render(X.hw_position(),    "hw_position")
_render(X.market_context(), "market_context")
_render(X.sizing_method(),  "sizing_method")
_render(X.moat_ladder(),    "moat_ladder")
_render(X.closing_reads(),  "closing_reads")

# thesis one-pager — exec wording (plain language, no trade jargon)
_render(H.thesis_onepager(
    context=[
        "This briefing reads Chile's market context — the economy, the cost pressure on mineral",
        "processing, and where advanced analytics fits — a working view, not a forecast.",
    ],
    view_lines=[
        "Chile's market for mineral-processing analytics is real, concentrated close to home,",
        "and under growing margin pressure — with no vendor clearly leading it yet. The advantage",
        "belongs to whoever already runs the control systems inside these plants: analytics is",
        "built on installed technology and operational trust, and both take decades to earn.",
    ],
    moves=[("01", "Concentrated, not global", "10+ major concentrators clustered in one region;\nChile and Peru together ≈70% of the global opportunity."),
           ("02", "Structural, not cyclical", "Cost advantage: 17% (2021) · 8–10% (2024) · ~4% (2030P);\n81% of the \\$104.5B capex pipeline targets brownfield."),
           ("03", "Positioned, not proven", "Installed base and trust sit with Honeywell Technologies;\na public flagship reference would lead the field.")],
    evidence="Evidence base: Valyu Deep Research desk study, corroborated by first-hand experience inside mining operations.",
    limit="Sizing: concentrator analytics ≈ \\$45–90M (2024 to 2034E) — too small to attract a platform war, large enough to anchor the analytics attach on a multi-billion installed control base.\nA derived estimate, not an analyst-reported segment — treat as indicative, not settled.",
    verdict="This is less a market to discover than a market to decide on — and the deciding is happening now, while the window is open.",
    moves_label="THREE READS",
), "thesis_onepager")

# counter-case (backup) — same as v4, verdict reworded in plain language
_render(H.counter_case(
    claim="\"The margin crisis makes mineral-processing analytics non-negotiable.\"  —  the deck's single load-bearing claim.",
    bear=[
        ("Margin pressure cuts software first", ["When margins compress, discretionary IT and", "analytics budgets are the easiest line to defer —", "cost-cutting can hit vendors, not help them."]),
        ("Tier-1 operators build in-house", ["The majors have the teams to build their own.", "Anglo American's IROC — 100+ in-house controls,", "+32% stability — proves it can be done internally."]),
    ],
    bull=[
        ("Cost-out analytics is not discretionary", ["Buying 1–5% recovery or 10–30% energy is cost-out,", "funded from opex savings — exactly the spend that", "survives a squeeze. It is defence, not indulgence."]),
        ("In-house is viable for ~2–3 players only", ["Only the largest operators can staff it; the mid-tier", "and most of the field must buy — and even Anglo buys", "components. The attach targets buy-not-build plants."]),
    ],
    verdict=("The bear case narrows the market — it does not close it.",
             ["The winner is the vendor already running these plants, attaching cost-out analytics",
              "at the reference sites, before the majors finish building and the window shuts."]),
), "counter_case")

# ---------------------------------------------------------------- pptx palette
INKc  = RGBColor(0x1a, 0x1a, 0x18); SECONDc = RGBColor(0x55, 0x53, 0x4d)
MUTEDc= RGBColor(0x8a, 0x87, 0x7f); HAIRc   = RGBColor(0xd8, 0xd4, 0xc9)
PAPERc= RGBColor(0xfb, 0xfa, 0xf7); ACCc    = RGBColor(0xb2, 0x18, 0x2b)
SLATEc= RGBColor(0x41, 0x60, 0x6e); SLATE_LTc = RGBColor(0x9d, 0xb2, 0xba)
SERIFp = "Georgia"; SANSp = "Arial"

prs = Presentation()
prs.slide_width  = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]

# ---------------------------------------------------------------- primitives
def add_slide(bg=PAPERc):
    s = prs.slides.add_slide(BLANK)
    s.background.fill.solid(); s.background.fill.fore_color.rgb = bg
    return s

def rect(s, x, y, w, h, color):
    shp = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.fill.solid(); shp.fill.fore_color.rgb = color
    shp.line.fill.background(); shp.shadow.inherit = False
    return shp

def textbox(s, x, y, w, h):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = 0; tf.margin_right = 0; tf.margin_top = 0; tf.margin_bottom = 0
    return tf

def add_runs(p, text, base=INKc, font=SANSp, size=14, bold=False, italic=False):
    r = p.add_run(); r.text = text
    r.font.name = font; r.font.size = Pt(size)
    r.font.bold = bold; r.font.italic = italic
    r.font.color.rgb = base

AUTHOR = "Nicolás Neira Navarrete"

def footer(s, page):
    rect(s, 0.5, 7.12, 12.33, 0.012, HAIRc)
    tf = textbox(s, 0.5, 7.17, 10.2, 0.25)
    p = tf.paragraphs[0]
    add_runs(p, AUTHOR, MUTEDc, SANSp, 8, bold=True)
    add_runs(p, "   ·   Chile — The Copper Economy   ·   Executive briefing", MUTEDc, SANSp, 8)
    if page is not None:
        tf2 = textbox(s, 10.9, 7.17, 1.93, 0.25)
        p = tf2.paragraphs[0]; p.alignment = PP_ALIGN.RIGHT
        add_runs(p, f"{page:02d}", MUTEDc, SANSp, 8)

def figure_slide(png, page):
    s = add_slide(); footer(s, page)
    iw, ih = Image.open(png).size; ar = iw / ih
    bx, by, bw, bh = 0.4, 0.34, 12.53, 6.66
    if bw / bh > ar:
        h = bh; w = h * ar
    else:
        w = bw; h = w / ar
    x = bx + (bw - w) / 2; y = by + (bh - h) / 2
    s.shapes.add_picture(png, Inches(x), Inches(y), Inches(w), Inches(h))
    return s

# ---------------------------------------------------------------- native slides
def cover_slide():
    s = add_slide()
    rect(s, 0.6, 0.62, 12.13, 0.045, ACCc)
    tf = textbox(s, 0.75, 1.5, 12, 1.5)
    add_runs(tf.paragraphs[0], "CHILE", INKc, SERIFp, 92, bold=True)
    tf = textbox(s, 0.8, 3.1, 12, 0.85)
    add_runs(tf.paragraphs[0], "The Copper Economy", INKc, SERIFp, 34)
    tf = textbox(s, 0.8, 4.15, 11.8, 0.7)
    add_runs(tf.paragraphs[0], "Market context, cost dynamics, and the advanced-analytics opportunity",
             SECONDc, SERIFp, 20)
    rect(s, 0.82, 5.30, 5.2, 0.02, HAIRc)
    tf = textbox(s, 0.82, 5.47, 11, 0.4)
    p = tf.paragraphs[0]
    add_runs(p, "EXECUTIVE BRIEFING", ACCc, SANSp, 12, bold=True)
    add_runs(p, "     ·     Operations Management review     ·     July 2026", MUTEDc, SANSp, 12)
    tf = textbox(s, 0.82, 5.99, 11, 0.5)
    p = tf.paragraphs[0]
    add_runs(p, "By ", MUTEDc, SANSp, 13)
    add_runs(p, AUTHOR, INKc, SERIFp, 16, bold=True)
    tf = textbox(s, 0.82, 6.90, 12, 0.35)
    add_runs(tf.paragraphs[0],
             "Prepared with Valyu Deep Research   ·   Figures illustrative unless cited",
             MUTEDc, SANSp, 9.5)

def roadmap_slide(page):
    """Twenty minutes, three questions — the exec agenda."""
    s = add_slide(); footer(s, page)
    rect(s, 0.5, 0.44, 12.33, 0.032, ACCc)
    tf = textbox(s, 0.5, 0.56, 11, 0.3)
    add_runs(tf.paragraphs[0], "HOW TO READ THIS", ACCc, SANSp, 12, bold=True)
    tf = textbox(s, 0.5, 1.0, 12.3, 0.9)
    add_runs(tf.paragraphs[0], "Twenty minutes, three questions", INKc, SERIFp, 34, bold=True)
    parts = [
        ("01", "How big is the stage?",
         "Chile in eight numbers — a copper economy where mining is 13% of GDP but 60% of exports.",
         "4 exhibits"),
        ("02", "Where does the money concentrate?",
         "A nameable list of plants, a margin crisis that makes analytics survival spend, and a $45–90M niche no vendor leads yet.",
         "8 exhibits"),
        ("03", "What do we take from it?",
         "The market, the pressure, and our position — reduced to three reads, then the conversation this table should have.",
         "2 slides"),
    ]
    y = 2.15
    for num, q, desc, tag in parts:
        tf = textbox(s, 0.7, y, 1.3, 0.9)
        add_runs(tf.paragraphs[0], num, ACCc, SERIFp, 34, bold=True)
        tf = textbox(s, 2.1, y - 0.04, 7.6, 0.65)
        add_runs(tf.paragraphs[0], q, INKc, SERIFp, 23, bold=True)
        tf = textbox(s, 2.1, y + 0.60, 9.3, 0.75)
        p = tf.paragraphs[0]; p.line_spacing = 1.12
        add_runs(p, desc, SECONDc, SANSp, 14)
        tf = textbox(s, 11.6, y + 0.10, 1.5, 0.4)
        p = tf.paragraphs[0]; p.alignment = PP_ALIGN.RIGHT
        add_runs(p, tag.upper(), MUTEDc, SANSp, 10, bold=True)
        rect(s, 0.7, y + 1.36, 12.1, 0.008, HAIRc)
        y += 1.50
    tf = textbox(s, 0.7, 6.72, 12.0, 0.35)
    p = tf.paragraphs[0]
    add_runs(p, "Backup exhibits follow the close — trade detail, market structure, and the bear case, ready for the conversation.",
             MUTEDc, SANSp, 12, italic=True)

def section_bar(s, label):
    """Small section tag drawn above a figure (replaces v4's divider slides)."""
    tf = textbox(s, 0.5, 0.06, 12.3, 0.3)
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.RIGHT
    add_runs(p, label.upper(), MUTEDc, SANSp, 10, bold=True)

def discussion_slide(page):
    """The closer — three questions for the open conversation."""
    s = add_slide(); footer(s, page)
    rect(s, 0.5, 0.44, 12.33, 0.032, ACCc)
    tf = textbox(s, 0.5, 0.56, 11, 0.3)
    add_runs(tf.paragraphs[0], "FOR THIS CONVERSATION", ACCc, SANSp, 12, bold=True)
    tf = textbox(s, 0.5, 1.0, 12.3, 0.9)
    add_runs(tf.paragraphs[0], "Three questions for this table", INKc, SERIFp, 34, bold=True)
    qs = [
        ("Do we read the market the same way?",
         "Small on paper ($45–55M today), but concentrated where we already stand — half of it in Chile, 81% of the capex wave on brownfield plants running our controls."),
        ("Which flagship becomes the public reference?",
         "No vendor owns the narrative yet. Converting one Chilean flagship into a visible concentrator-analytics reference would define the category — the window is open, and Escondida's March 2026 partnership shows it is closing."),
        ("What would it take to commit this cycle?",
         "The assets — installed base, domain trust, local bench — already exist. The scarcest input is the decision: the survival-capex wave being spent now decides who owns the reference sites for the next decade."),
    ]
    y = 2.3
    for i, (q, d) in enumerate(qs, 1):
        tf = textbox(s, 0.7, y, 1.1, 0.8)
        add_runs(tf.paragraphs[0], f"0{i}", SLATE_LTc, SERIFp, 32, bold=True)
        tf = textbox(s, 1.9, y - 0.03, 10.9, 0.6)
        add_runs(tf.paragraphs[0], q, INKc, SERIFp, 21, bold=True)
        tf = textbox(s, 1.9, y + 0.56, 10.7, 0.85)
        p = tf.paragraphs[0]; p.line_spacing = 1.14
        add_runs(p, d, SECONDc, SANSp, 13.5)
        y += 1.52
    rect(s, 0.7, 6.75, 12.1, 0.008, HAIRc)

def backup_divider(page):
    s = add_slide(); footer(s, page)
    rect(s, 0.5, 0.44, 12.33, 0.032, ACCc)
    tf = textbox(s, 9.2, 0.8, 3.6, 2.2)
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.RIGHT
    add_runs(p, "A", SLATE_LTc, SERIFp, 120, bold=True)
    tf = textbox(s, 0.7, 3.0, 8.6, 0.35)
    add_runs(tf.paragraphs[0], "BACKUP", ACCc, SANSp, 12, bold=True)
    tf = textbox(s, 0.7, 3.4, 10.5, 1.4)
    add_runs(tf.paragraphs[0], "For the conversation", INKc, SERIFp, 38, bold=True)
    tf = textbox(s, 0.72, 4.6, 11.2, 1.6)
    p = tf.paragraphs[0]; p.line_spacing = 1.2
    add_runs(p, "Four exhibits held in reserve — who buys Chile's exports, how concentrated world "
                "copper is, who writes the cheques, and the bear case answered head-on.",
             SECONDc, SERIFp, 17)

# ---------------------------------------------------------------- assemble
cover_slide()
page = 1
figure_slide(figs["thesis_onepager"], page); page += 1     # the one-page view
roadmap_slide(page); page += 1

CORE = [
    ("kpi_band",             "Part 01 · The stage"),
    ("export_cascade",       "Part 01 · The stage"),
    ("gdp_partition",        "Part 01 · The stage"),
    ("mining_deepdive_deck", "Part 01 · The stage"),
    ("chile_concentrators",  "Part 02 · The market"),
    ("margin_crisis_tree",   "Part 02 · The market"),
    ("capital_pipeline",     "Part 02 · The market"),
    ("hw_position",          "Part 02 · The market"),
    ("market_context",       "Part 02 · The market"),
    ("sizing_method",        "Part 02 · The market"),
    ("geo_hourglass",        "Part 02 · The market"),
    ("moat_ladder",          "Part 02 · The market"),
    ("closing_reads",        "Part 03 · The read"),
]
for name, tag in CORE:
    s = figure_slide(figs[name], page); section_bar(s, tag); page += 1

discussion_slide(page); page += 1
backup_divider(page); page += 1

for name in ("trade_overview", "copper_concentration", "market_structure", "counter_case"):
    s = figure_slide(figs[name], page); section_bar(s, "Backup"); page += 1

out = os.path.join(ROOT, "deck/Chile-Copper-Concentrator-Analytics-Exec.pptx")
prs.save(out)
print(f"saved {out}  ·  {len(prs.slides._sldIdLst)} slides")
