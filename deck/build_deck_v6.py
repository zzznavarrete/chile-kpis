#!/usr/bin/env python3
"""Build the standalone Advanced Analytics operating-plan deck (v6).

A self-contained, investment-banking-style pack (action titles, dense panels)
for scaling the Advanced Analytics team — Honeywell Chile — from a
project-product portfolio into a repeatable engine. Exhibits live in
src/chile_kpis_v6.py; this script renders them and wraps a native cover +
contents around them. It does NOT depend on the copper-market notebook.
"""
import os, sys, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, "src")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import chile_kpis_helpers as H
from chile_kpis_helpers import PAPER
H.apply_theme()
import chile_kpis_v6 as V6

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from PIL import Image

ROOT = "/Users/nicolasnn/Training (study)/code/chile-kpis"
ASSETS = os.path.join(ROOT, "deck/assets_v6"); os.makedirs(ASSETS, exist_ok=True)

# ---------------------------------------------------------------- render exhibits
ORDER = [
    "v6_plan_on_a_page", "v6_portfolio_engine", "v6_momentum", "v6_productization_economics",
    "v6_productization_mechanics", "v6_operating", "v6_engines", "v6_sales", "v6_value",
    "v6_genai", "v6_smartapc", "v6_positioning", "v6_tracker", "v6_roadmap", "v6_ask",
]
exhibit_pngs = []
for i, name in enumerate(ORDER, 1):
    fig = getattr(V6, name)()
    p = os.path.join(ASSETS, f"ex{i:02d}_{name}.png")
    fig.savefig(p, dpi=200, facecolor=PAPER); plt.close(fig)
    exhibit_pngs.append(p)
print(f"rendered {len(exhibit_pngs)} exhibits")

# ---------------------------------------------------------------- palette / chrome
INK   = RGBColor(0x1a, 0x1a, 0x18); SECOND = RGBColor(0x55, 0x53, 0x4d)
MUTED = RGBColor(0x8a, 0x87, 0x7f); HAIR   = RGBColor(0xd8, 0xd4, 0xc9)
PAPERc= RGBColor(0xfb, 0xfa, 0xf7); ACC    = RGBColor(0xb2, 0x18, 0x2b)
SLATEc= RGBColor(0x41, 0x60, 0x6e); SLATE_LTc = RGBColor(0x9d, 0xb2, 0xba)
SERIF = "Georgia"; SANS = "Arial"
AUTHOR = "Nicolás Neira Navarrete"
DECK   = "Advanced Analytics — Honeywell Chile"

prs = Presentation()
prs.slide_width  = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]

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

def run(p, text, base=INK, font=SANS, size=14, bold=False, italic=False):
    r = p.add_run(); r.text = text
    r.font.name = font; r.font.size = Pt(size); r.font.bold = bold
    r.font.italic = italic; r.font.color.rgb = base

def pagenum(s, n):
    tf = textbox(s, 6.17, 7.16, 1.0, 0.25)
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    run(p, f"{n:02d}", MUTED, SANS, 8)

# ---------------------------------------------------------------- cover + contents
def cover_slide():
    s = add_slide()
    tf = textbox(s, 0.8, 0.66, 12, 0.35)
    run(tf.paragraphs[0], "HONEYWELL  ·  ADVANCED ANALYTICS — CHILE", MUTED, SANS, 11, bold=True)
    rect(s, 0.82, 1.12, 12.1, 0.045, ACC)
    tf = textbox(s, 0.8, 1.95, 12, 1.4)
    run(tf.paragraphs[0], "Scaling Advanced Analytics", INK, SERIF, 52, bold=True)
    tf = textbox(s, 0.82, 3.35, 12, 0.8)
    run(tf.paragraphs[0], "From a project-product portfolio to a repeatable engine", SECOND, SERIF, 24)
    rect(s, 0.84, 4.5, 5.2, 0.02, HAIR)
    tf = textbox(s, 0.84, 4.68, 12, 0.4)
    p = tf.paragraphs[0]
    run(p, "OPERATING PLAN & GO-TO-MARKET", ACC, SANS, 11, bold=True)
    run(p, "     ·     July 2026", MUTED, SANS, 11)
    tf = textbox(s, 0.84, 5.98, 11, 0.5)
    p = tf.paragraphs[0]
    run(p, "By ", MUTED, SANS, 13)
    run(p, AUTHOR, INK, SERIF, 15, bold=True)
    tf = textbox(s, 0.84, 6.92, 12, 0.35)
    run(tf.paragraphs[0], "Internal working view   ·   figures illustrative or derived unless stated",
        MUTED, SANS, 9)

def contents_slide(n):
    s = add_slide()
    rect(s, 0.5, 0.44, 12.33, 0.032, ACC)
    tf = textbox(s, 0.5, 0.52, 11, 0.3)
    run(tf.paragraphs[0], "CONTENTS", ACC, SANS, 10.5, bold=True)
    tf = textbox(s, 0.5, 0.9, 12.3, 0.8)
    run(tf.paragraphs[0], "What this pack covers", INK, SERIF, 26, bold=True)
    rows = [
        ("01", "Executive summary", "the plan on a page", "Ex 1"),
        ("02", "Where we stand", "the project-product portfolio & its momentum", "Ex 2–3"),
        ("03", "The core opportunity", "productize the flagship to scale", "Ex 4–5"),
        ("04", "Operating model", "a Build team and a Deploy motion", "Ex 6"),
        ("05", "Go-to-market", "the demand engines, Sales, and the value instrument", "Ex 7–9"),
        ("06", "Frontier & positioning", "agentic, Smart APC, and where we win", "Ex 10–12"),
        ("07", "Execution", "funding, the roadmap, and the ask", "Ex 13–15"),
    ]
    y = 1.95
    for num, title, desc, ex in rows:
        tf = textbox(s, 0.7, y, 1.2, 0.7)
        run(tf.paragraphs[0], num, ACC, SERIF, 22, bold=True)
        tf = textbox(s, 2.0, y - 0.01, 5.2, 0.6)
        run(tf.paragraphs[0], title, INK, SERIF, 17, bold=True)
        tf = textbox(s, 6.9, y + 0.07, 5.0, 0.6)
        run(tf.paragraphs[0], desc, SECOND, SANS, 11, italic=True)
        tf = textbox(s, 11.9, y + 0.05, 0.95, 0.5)
        pex = tf.paragraphs[0]; pex.alignment = PP_ALIGN.RIGHT
        run(pex, ex, MUTED, SANS, 9.5, bold=True)
        rect(s, 0.7, y + 0.62, 12.1, 0.008, HAIR)
        y += 0.72
    pagenum(s, n)

def figure_slide(png, n):
    s = add_slide()
    iw, ih = Image.open(png).size; ar = iw / ih
    bx, by, bw, bh = 0.4, 0.3, 12.53, 6.7
    if bw / bh > ar:
        h = bh; w = h * ar
    else:
        w = bw; h = w / ar
    x = bx + (bw - w) / 2; y = by + (bh - h) / 2
    s.shapes.add_picture(png, Inches(x), Inches(y), Inches(w), Inches(h))
    pagenum(s, n)

# ---------------------------------------------------------------- assemble
cover_slide()
n = 1
contents_slide(n); n += 1
for png in exhibit_pngs:
    figure_slide(png, n); n += 1

out = os.path.join(ROOT, "deck/Advanced-Analytics-Operating-Plan.pptx")
prs.save(out)
print(f"saved {out}  ·  {len(prs.slides._sldIdLst)} slides")
