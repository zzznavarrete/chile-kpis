#!/usr/bin/env python3
"""Build v3 of the minimalist 'Advanced Analytics — Operating & Growth Plan'.

The curated cut for Operations Management. Adds, over v2: a one-page synthesis
of the whole plan right after the contents (the endgame first); the corrected
2019-origin journey; a Codelco installed-base slide (the golden opportunity);
the two-arms slide (development + deployment, with the bench, subtly); a
line-tracker ladder on every line-by-line page; and grouped dimensions (four
moves) on the map and the unified plan. Exhibits in src/chile_kpis_v7.py.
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
import chile_kpis_v7 as V7

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from PIL import Image

ROOT = "/Users/nicolasnn/Training (study)/code/chile-kpis"
ASSETS = os.path.join(ROOT, "deck/assets_v7_3"); os.makedirs(ASSETS, exist_ok=True)
N = 21

def render(fig, name):
    p = os.path.join(ASSETS, f"{name}.png"); fig.savefig(p, dpi=200, facecolor=PAPER); plt.close(fig); return p

exhibits = []
k = 1
def add(fig, name):
    global k
    exhibits.append(render(fig, f"{k:02d}_{name}")); k += 1

add(V7.v7_onepager(marker=f"1 / {N}"), "onepager")
add(V7.v7_journey(marker=f"2 / {N}"), "journey")
add(V7.v7_portfolio(marker=f"3 / {N}"), "portfolio")
add(V7.v7_momentum(marker=f"4 / {N}"), "momentum")
add(V7.v7_installed_base(marker=f"5 / {N}"), "installed_base")
add(V7.v7_opportunity(marker=f"6 / {N}"), "opportunity")
add(V7.v7_positioning(marker=f"7 / {N}"), "positioning")
add(V7.v7_two_arms(marker=f"8 / {N}"), "two_arms")
add(V7.v7_core_move(marker=f"9 / {N}"), "core_move")
add(V7.v7_six_lines(marker=f"10 / {N}"), "six_lines")
for i, ln in enumerate(V7.LINES, 1):
    add(V7.v7_line_roadmap(ln["eyebrow"], ln["title"], ln["aim"], ln["phases"],
                           results=ln["results"], signal=ln["signal"],
                           marker=f"{10 + i} / {N}", progress=i), f"line{i}")
add(V7.v7_sales(marker=f"17 / {N}"), "sales")
add(V7.v7_assessments(marker=f"18 / {N}"), "assessments")
add(V7.v7_unified(marker=f"19 / {N}"), "unified")
add(V7.v7_next_steps(marker=f"20 / {N}"), "next_steps")
add(V7.v7_vision(marker=f"21 / {N}"), "vision")
print(f"rendered {len(exhibits)} exhibits")

# ---------------------------------------------------------------- pptx
INK   = RGBColor(0x1a, 0x1a, 0x18); SECOND = RGBColor(0x55, 0x53, 0x4d)
MUTED = RGBColor(0x8a, 0x87, 0x7f); HAIR   = RGBColor(0xd8, 0xd4, 0xc9)
PAPERc= RGBColor(0xfb, 0xfa, 0xf7); ACC    = RGBColor(0xb2, 0x18, 0x2b)
SERIF = "Georgia"; SANS = "Arial"
AUTHOR = "Nicolás Neira Navarrete"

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

def cover_slide():
    s = add_slide()
    tf = textbox(s, 0.8, 0.7, 12, 0.35)
    run(tf.paragraphs[0], "HONEYWELL  ·  ADVANCED ANALYTICS — CHILE", MUTED, SANS, 11, bold=True)
    rect(s, 0.82, 1.16, 12.1, 0.03, ACC)
    tf = textbox(s, 0.8, 2.0, 12, 1.2)
    run(tf.paragraphs[0], "Advanced Analytics", INK, SERIF, 50, bold=True)
    tf = textbox(s, 0.82, 3.28, 12, 0.9)
    run(tf.paragraphs[0], "Operating & Growth Plan", SECOND, SERIF, 30)
    tf = textbox(s, 0.82, 4.35, 12, 0.8)
    run(tf.paragraphs[0], "Where we come from, where we're heading, and the six lines of action to get there",
        SECOND, SERIF, 17, italic=True)
    rect(s, 0.84, 5.35, 5.2, 0.02, HAIR)
    tf = textbox(s, 0.84, 5.52, 12, 0.4)
    p = tf.paragraphs[0]
    run(p, "SIX LINES OF ACTION · A 12-MONTH PATH", ACC, SANS, 11, bold=True)
    run(p, "     ·     July 2026", MUTED, SANS, 11)
    tf = textbox(s, 0.84, 6.35, 11, 0.5)
    p = tf.paragraphs[0]
    run(p, "By ", MUTED, SANS, 13)
    run(p, AUTHOR, INK, SERIF, 15, bold=True)

def contents_slide(n):
    s = add_slide()
    rect(s, 0.5, 0.44, 12.33, 0.028, ACC)
    tf = textbox(s, 0.5, 0.54, 11, 0.3)
    run(tf.paragraphs[0], "CONTENTS", ACC, SANS, 10.5, bold=True)
    tf = textbox(s, 0.5, 0.92, 12.3, 0.8)
    run(tf.paragraphs[0], "The story, then the plan", INK, SERIF, 26, bold=True)
    rows = [
        ("01", "The plan on one page", "the endgame first, so the detail never overwhelms", "1"),
        ("02", "Where we come from", "the journey since 2019, the products, the momentum", "2–4"),
        ("03", "The opportunity", "the installed base, why now, and why we win", "5–7"),
        ("04", "The team & the move", "two arms — and the shift from projects to products", "8–9"),
        ("05", "The plan, line by line", "six lines of action · 1–3 / 3–6 / 6–12 months", "10–16"),
        ("06", "Go-to-market, in detail", "the sales channel and the assessments playbook", "17–18"),
        ("07", "Close", "the unified plan, next steps, and where this goes", "19–21"),
    ]
    y = 1.95
    for num, title, desc, pg in rows:
        tf = textbox(s, 0.7, y, 1.2, 0.7)
        run(tf.paragraphs[0], num, ACC, SERIF, 22, bold=True)
        tf = textbox(s, 2.0, y - 0.01, 5.4, 0.6)
        run(tf.paragraphs[0], title, INK, SERIF, 17, bold=True)
        tf = textbox(s, 7.0, y + 0.07, 5.0, 0.6)
        run(tf.paragraphs[0], desc, SECOND, SANS, 11, italic=True)
        tf = textbox(s, 11.9, y + 0.05, 0.95, 0.5)
        pex = tf.paragraphs[0]; pex.alignment = PP_ALIGN.RIGHT
        run(pex, pg, MUTED, SANS, 9.5, bold=True)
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

cover_slide()
n = 1
contents_slide(n); n += 1
for png in exhibits:
    figure_slide(png, n); n += 1

out = os.path.join(ROOT, "deck/Advanced-Analytics-Operating-Growth-Plan-v3.pptx")
prs.save(out)
print(f"saved {out}  ·  {len(prs.slides._sldIdLst)} slides")
