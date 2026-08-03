#!/usr/bin/env python3
"""Build the v5 .pptx from the chile-kpis notebook + the v5 strategy chapter.

Reproduces the v4 market briefing (cover, thesis, agenda, notebook cells,
counter-case) and then appends a seventh section — "From Insight to Action" —
the go-to-market + operating-model chapter for the Advanced Analytics team.
The v5 exhibits live in src/chile_kpis_v5.py and render at the same wide 16:9
canvas as the other deck exhibits, so the whole deck reads as one document.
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
import chile_kpis_v5 as V                 # the v5 chapter exhibits
H.apply_theme()

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from PIL import Image

ROOT = "/Users/nicolasnn/Training (study)/code/chile-kpis"
NB   = json.load(open(os.path.join(ROOT, "src/main_notebook.ipynb")))
ASSETS = os.path.join(ROOT, "deck/assets"); os.makedirs(ASSETS, exist_ok=True)

# ---------------------------------------------------------------- render figures
ns = {"np": np, "plt": plt}
ns.update({k: getattr(H, k) for k in dir(H) if not k.startswith("_")})
plt.show = lambda *a, **k: None

# render these tall figures in their wide 16:9 deck layout
_DECKIFY = ("competitive_landscape", "market_sizing", "moat_core",
            "margin_crisis_tree", "capital_pipeline", "closing_recommendations")
for _n in _DECKIFY:
    ns[_n] = (lambda f: (lambda *a, **k: f(*a, **{**k, "deck": True})))(getattr(H, _n))

fig_assets = {}
for i, c in enumerate(NB["cells"]):
    if c["cell_type"] != "code" or i == 0:
        continue
    src = "".join(c["source"])
    if not src.strip() or "import chile_kpis_helpers" in src:
        continue
    exec(compile(src, f"cell{i}", "exec"), ns)          # data + figure cells
    m = re.search(r"\bfig\s*=\s*(\w+)\(", src)
    if not m:
        continue
    builder = m.group(1)
    fig = ns["fig"]
    if builder == "mining_deepdive":
        plt.close(fig)
        fig = ns["mining_deepdive_deck"](ns["copper_price"])
    path = os.path.join(ASSETS, f"fig_{i:02d}.png")
    fig.savefig(path, dpi=200, facecolor=PAPER)
    plt.close(fig)
    fig_assets[i] = path
print(f"rendered {len(fig_assets)} figures")

# ---------------------------------------------------------------- deck-only exhibits
def _render(fig, name):
    p = os.path.join(ASSETS, f"{name}.png"); fig.savefig(p, dpi=200, facecolor=PAPER); plt.close(fig); return p

THESIS = _render(H.thesis_onepager(
    context=[
        "This briefing sizes the market, traces the cost dynamics squeezing it, and locates where the",
        "AI/analytics opportunity may sit — a working view for a reader weighing the space, not a forecast.",
    ],
    view_lines=[
        "Chile's market for mineral-processing analytics appears concentrated and margin-",
        "pressured, with no clearly dominant vendor. On the evidence, an incumbent could",
        "capture it by leveraging an installed control base to attach the analytics layer at",
        "key reference sites (the concentrators) — before tier-1 operators internalize these builds.",
    ],
    moves=[("01", "Chile first", "Half the global opportunity\nappears to sit in one country."),
           ("02", "Enter through partners", "Channels and OEMs seem to\nbeat direct-to-operator sales."),
           ("03", "Own the wedge", "A $45–90M niche one\ncommitted player could define.")],
    evidence="Evidence base: Valyu Deep Research desk study, corroborated by first-hand experience inside mining operations.",
    limit="Limit: the concentrator wedge sizing is a derived estimate, not an analyst-reported segment — treat as indicative, not settled.",
    verdict="On balance this reads more as a market to be claimed than discovered — where the scarcest input may be the decision to commit while the window still looks open.",
), "x_thesis")

COUNTER = _render(H.counter_case(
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
             ["The winner is the incumbent that attaches cost-out analytics to plants it already runs,",
              "at the reference sites, before the majors finish building and the window shuts."]),
), "x_counter")

# ---- v5 chapter exhibits (From Insight to Action) ----
V5_BUILDERS = [
    "v5_onepager", "v5_portfolio", "v5_productization", "v5_engines",
    "v5_value_bridge", "v5_sales", "v5_operating", "v5_bench",
    "v5_adjacencies", "v5_tracker", "v5_roadmap", "v5_ask",
]
V5_FIGS = [_render(getattr(V, n)(), n) for n in V5_BUILDERS]
V5_STANDFIRST = [("para",
    "The briefing made the case for the market. This final chapter turns inward: given that "
    "opportunity, how the Advanced Analytics team in Chile turns a proven pilot into a scalable "
    "product — using the channels already in motion, the people already here, and no new budget "
    "on day one.")]
print(f"rendered {len(V5_FIGS)} v5 exhibits")

# ---------------------------------------------------------------- pptx palette
INK   = RGBColor(0x1a, 0x1a, 0x18); SECOND = RGBColor(0x55, 0x53, 0x4d)
MUTED = RGBColor(0x8a, 0x87, 0x7f); HAIR   = RGBColor(0xd8, 0xd4, 0xc9)
PAPERc= RGBColor(0xfb, 0xfa, 0xf7); ACC    = RGBColor(0xb2, 0x18, 0x2b)
SLATEc= RGBColor(0x41, 0x60, 0x6e); SLATE_LTc = RGBColor(0x9d, 0xb2, 0xba)
SERIF = "Georgia"; SANS = "Arial"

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

def parse_inline(text):
    out = []
    for tok in re.split(r'(\*\*[^*]+\*\*|\*[^*]+\*)', text):
        if not tok:
            continue
        if tok.startswith("**") and tok.endswith("**"):
            out.append((tok[2:-2], True, False))
        elif tok.startswith("*") and tok.endswith("*"):
            out.append((tok[1:-1], False, True))
        else:
            out.append((tok, False, False))
    return out

def add_runs(p, text, base=INK, font=SANS, size=14, bold=False, italic=False, bold_pop=None):
    for seg, b, it in parse_inline(text):
        r = p.add_run(); r.text = seg
        r.font.name = font; r.font.size = Pt(size)
        is_bold = bold or b
        r.font.bold = is_bold; r.font.italic = italic or it
        r.font.color.rgb = (bold_pop if (is_bold and bold_pop is not None) else base)

def hang(p, indent=0.26):
    pPr = p._p.get_or_add_pPr()
    pPr.set("marL", str(int(Inches(indent))))
    pPr.set("indent", str(int(-Inches(indent))))

# ---------------------------------------------------------------- markdown model
def parse_blocks(src):
    blocks, lines, i = [], src.split("\n"), 0
    while i < len(lines):
        ln = lines[i].rstrip()
        if not ln.strip():
            i += 1; continue
        if ln.startswith("## "):
            blocks.append(("h2", ln[3:].strip()))
        elif ln.startswith("### "):
            blocks.append(("h3", ln[4:].strip()))
        elif ln.startswith(">"):
            qlines = []
            while i < len(lines) and lines[i].lstrip().startswith(">"):
                inner = lines[i].lstrip()[1:].strip()
                if inner:
                    if inner.startswith("### "):
                        qlines.append(("qh", inner[4:].strip()))
                    else:
                        qlines.append(("q", inner))
                i += 1
            blocks.append(("quote", qlines)); continue
        elif ln.startswith("- "):
            blocks.append(("bullet", ln[2:].strip()))
        elif ln.strip() == "---":
            pass
        else:
            blocks.append(("para", ln.strip()))
        i += 1
    return blocks

def body_len(blocks):
    n = 0
    for t, v in blocks:
        if t == "quote":
            n += sum(len(x[1]) for x in v)
        elif isinstance(v, str):
            n += len(v)
    return n

def pick_size(n):
    return 15 if n < 480 else 14 if n < 780 else 13 if n < 1080 else 12 if n < 1450 else 11

# ---------------------------------------------------------------- chrome
AUTHOR = "Nicolás Neira Navarrete"

def footer(s, page):
    rect(s, 0.5, 7.12, 12.33, 0.012, HAIR)
    tf = textbox(s, 0.5, 7.17, 10.2, 0.25)
    p = tf.paragraphs[0]
    add_runs(p, AUTHOR, MUTED, SANS, 8, bold=True)
    add_runs(p, "   ·   Chile — The Copper Economy", MUTED, SANS, 8)
    if page is not None:
        tf2 = textbox(s, 10.9, 7.17, 1.93, 0.25)
        p = tf2.paragraphs[0]; p.alignment = PP_ALIGN.RIGHT
        add_runs(p, f"{page:02d}", MUTED, SANS, 8)

def topbar(s, kicker):
    rect(s, 0.5, 0.44, 12.33, 0.032, ACC)
    tf = textbox(s, 0.5, 0.52, 11, 0.3)
    add_runs(tf.paragraphs[0], kicker.upper(), ACC, SANS, 10.5, bold=True)

# ---------------------------------------------------------------- slide builders
def cover_slide():
    s = add_slide()
    rect(s, 0.6, 0.62, 12.13, 0.045, ACC)
    tf = textbox(s, 0.75, 1.65, 12, 1.5)
    add_runs(tf.paragraphs[0], "CHILE", INK, SERIF, 90, bold=True)
    tf = textbox(s, 0.8, 3.2, 12, 0.85)
    add_runs(tf.paragraphs[0], "The Copper Economy", INK, SERIF, 33)
    tf = textbox(s, 0.8, 4.28, 11.8, 0.7)
    add_runs(tf.paragraphs[0], "Market Sizing, Cost Dynamics, and AI/Analytics Opportunity",
             SECOND, SERIF, 20)
    rect(s, 0.82, 5.42, 5.2, 0.02, HAIR)
    tf = textbox(s, 0.82, 5.59, 11, 0.4)
    p = tf.paragraphs[0]
    add_runs(p, "MARKET BRIEFING", ACC, SANS, 11, bold=True)
    add_runs(p, "     ·     July 2026", MUTED, SANS, 11)
    tf = textbox(s, 0.82, 6.09, 11, 0.5)
    p = tf.paragraphs[0]
    add_runs(p, "By ", MUTED, SANS, 13)
    add_runs(p, AUTHOR, INK, SERIF, 15, bold=True)
    tf = textbox(s, 0.82, 6.95, 12, 0.35)
    add_runs(tf.paragraphs[0],
             "Prepared with Valyu Deep Research   ·   Figures illustrative unless cited",
             MUTED, SANS, 9)

def agenda_slide(page):
    s = add_slide(); footer(s, page); topbar(s, "Contents")
    tf = textbox(s, 0.5, 0.82, 12.3, 0.8)
    add_runs(tf.paragraphs[0], "What this briefing covers", INK, SERIF, 26, bold=True)
    rows = [
        ("01", "Macro perspective", "the 30-second view of the economy"),
        ("02", "Trade & exports", "a copper economy, and who buys it"),
        ("03", "GDP breakdown", "where output is actually generated"),
        ("04", "Mining", "everything flows from copper"),
        ("05", "The concentrator market", "where advanced analytics competes"),
        ("06", "Conclusions", "the whole thesis, reduced to three moves"),
        ("07", "From insight to action", "the plan for the group — go-to-market & operating model"),
    ]
    y = 1.92
    for num, title, desc in rows:
        tf = textbox(s, 0.7, y, 1.2, 0.7)
        add_runs(tf.paragraphs[0], num, ACC, SERIF, 24, bold=True)
        tf = textbox(s, 2.0, y - 0.01, 5.6, 0.6)
        add_runs(tf.paragraphs[0], title, INK, SERIF, 18, bold=True)
        tf = textbox(s, 7.4, y + 0.06, 5.4, 0.6)
        add_runs(tf.paragraphs[0], desc, SECOND, SANS, 11.5, italic=True)
        rect(s, 0.7, y + 0.62, 12.1, 0.008, HAIR)
        y += 0.72

def divider_slide(title, standfirst_blocks, secnum, page):
    s = add_slide(); footer(s, page)
    rect(s, 0.5, 0.44, 12.33, 0.032, ACC)
    tf = textbox(s, 9.7, 0.66, 3.13, 2.2)
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.RIGHT
    add_runs(p, f"{secnum:02d}", SLATE_LTc, SERIF, 120, bold=True)
    tf = textbox(s, 0.7, 2.5, 8.6, 0.35)
    add_runs(tf.paragraphs[0], f"SECTION {secnum:02d}", ACC, SANS, 11, bold=True)
    tf = textbox(s, 0.7, 2.86, 8.7, 1.7)
    add_runs(tf.paragraphs[0], title, INK, SERIF, 36, bold=True)
    n = sum(len(x[1]) for t, v in standfirst_blocks if t == "quote" for x in v) \
        + sum(len(v) for t, v in standfirst_blocks if t == "para" and isinstance(v, str))
    sz = 17 if n < 240 else 15 if n < 440 else 13 if n < 720 else 12 if n < 1000 else 11
    tf = textbox(s, 0.72, 4.55, 11.6, 2.45)          # ends 7.0, just above footer
    first = True
    for t, v in standfirst_blocks:
        if t == "quote":
            for kind, txt in v:
                p = tf.paragraphs[0] if first else tf.add_paragraph(); first = False
                p.alignment = PP_ALIGN.JUSTIFY; p.line_spacing = 1.16; p.space_after = Pt(6)
                add_runs(p, txt, SECOND, SERIF, sz, bold_pop=INK)
        elif t == "para":
            p = tf.paragraphs[0] if first else tf.add_paragraph(); first = False
            p.alignment = PP_ALIGN.JUSTIFY; p.line_spacing = 1.16; p.space_after = Pt(6)
            add_runs(p, v, SECOND, SERIF, max(sz - 2, 11), bold_pop=INK)

def split_heading(blocks):
    if not blocks:
        return None, blocks
    t, v = blocks[0]
    if t == "h3":
        return v, blocks[1:]
    if t == "para" and re.fullmatch(r"\*\*[^*]+\*\*", v.strip()):
        return v.strip()[2:-2], blocks[1:]
    if t == "quote" and v and v[0][0] == "qh":
        head = v[0][1]
        rest = [("quote", v[1:])] + blocks[1:] if len(v) > 1 else blocks[1:]
        return head, rest
    return None, blocks

def content_slide(blocks, kicker, page):
    s = add_slide(); footer(s, page); topbar(s, kicker)
    heading, body = split_heading(blocks)
    if heading:
        tf = textbox(s, 0.5, 0.82, 12.3, 0.8)
        add_runs(tf.paragraphs[0], heading, INK, SERIF, 23, bold=True)
        y = 1.68
    else:
        y = 1.2
    size = pick_size(body_len(body))
    tf = textbox(s, 0.5, y, 12.33, 7.02 - y)
    first = True
    for t, v in body:
        if t == "quote":
            for kind, txt in v:
                p = tf.paragraphs[0] if first else tf.add_paragraph(); first = False
                p.alignment = PP_ALIGN.JUSTIFY; p.line_spacing = 1.16; p.space_after = Pt(7)
                if kind == "qh":
                    add_runs(p, txt, INK, SERIF, size + 3, bold=True)
                else:
                    add_runs(p, txt, INK, SERIF, size + 1.5, bold_pop=INK)
        elif t == "bullet":
            p = tf.paragraphs[0] if first else tf.add_paragraph(); first = False
            p.alignment = PP_ALIGN.JUSTIFY; p.line_spacing = 1.12; p.space_after = Pt(6)
            hang(p)
            r = p.add_run(); r.text = "•   "
            r.font.name = SANS; r.font.size = Pt(size); r.font.bold = True; r.font.color.rgb = ACC
            add_runs(p, v, SECOND, SANS, size, bold_pop=INK)
        elif t == "para":
            p = tf.paragraphs[0] if first else tf.add_paragraph(); first = False
            p.alignment = PP_ALIGN.JUSTIFY; p.line_spacing = 1.14; p.space_after = Pt(6)
            if re.fullmatch(r"\*[^*]+\*", v.strip()):          # whole-italic caption (sharp comment / refs)
                add_runs(p, v, SECOND, SANS, max(size - 1.5, 9.5), italic=True)
            elif re.fullmatch(r"\*\*[^*]+\*\*", v.strip()):     # standalone bold = subhead
                add_runs(p, v, INK, SANS, size + 0.5, bold=True)
            else:
                add_runs(p, v, SECOND, SANS, size, bold_pop=INK)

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

# ---------------------------------------------------------------- assemble
SECTION_NAME = {1: "Macro perspective", 2: "Trade & exports", 3: "GDP breakdown",
                4: "Mining", 5: "The concentrator market", 6: "Conclusions",
                7: "From insight to action"}

cover_slide()
page = 1
figure_slide(THESIS, page); page += 1          # thesis, immediately after cover
agenda_slide(page); page += 1
secnum = 0
for i, c in enumerate(NB["cells"]):
    if i == 0:
        continue
    if c["cell_type"] == "markdown":
        src = "".join(c["source"]).strip()
        if not src:
            continue
        blocks = parse_blocks(src)
        if blocks and blocks[0][0] == "h2":
            secnum += 1
            divider_slide(blocks[0][1], blocks[1:], secnum, page)
        else:
            content_slide(blocks, SECTION_NAME.get(secnum, "Chile"), page)
        page += 1
    elif c["cell_type"] == "code" and i in fig_assets:
        figure_slide(fig_assets[i], page); page += 1
    # deck-only counter-case exhibit, placed by narrative position
    if i == 33:                                 # after the competitive-landscape observations
        figure_slide(COUNTER, page); page += 1

# ---- v5 chapter: divider + 12 exhibits ----
secnum += 1
divider_slide("From Insight to Action", V5_STANDFIRST, secnum, page); page += 1
for p_png in V5_FIGS:
    figure_slide(p_png, page); page += 1

out = os.path.join(ROOT, "deck/Chile-Copper-Concentrator-Analytics-v5.pptx")
prs.save(out)
print(f"saved {out}  ·  {len(prs.slides._sldIdLst)} slides")
