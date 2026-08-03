#!/usr/bin/env python3
"""Build the minimalist 'Advanced Analytics — Operating & Growth Plan' deck.

Pragmatic, ops-manager tone; box-free, hairline-structured exhibits; a
per-dimension roadmap (1–3 / 3–6 / 6–12 months) for each of the six lines of
action, plus dedicated Sales and Assessments playbooks, ending in the unified
one-page plan. Exhibits in src/chile_kpis_v7.py.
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
ASSETS = os.path.join(ROOT, "deck/assets_v7"); os.makedirs(ASSETS, exist_ok=True)

# ---------------------------------------------------------------- line content
LINES = [
    dict(eyebrow="Line 1 · Portfolio", marker="Line 1 / 6",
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
    dict(eyebrow="Line 2 · Productize", marker="Line 2 / 6",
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
    dict(eyebrow="Line 3 · Operating model", marker="Line 3 / 6",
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
    dict(eyebrow="Line 4 · Go-to-market", marker="Line 4 / 6",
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
    dict(eyebrow="Line 5 · Frontier", marker="Line 5 / 6",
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
    dict(eyebrow="Line 6 · Funding & cadence", marker="Line 6 / 6",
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

# ---------------------------------------------------------------- render exhibits
def render(fig, name):
    p = os.path.join(ASSETS, f"{name}.png"); fig.savefig(p, dpi=200, facecolor=PAPER); plt.close(fig); return p

exhibits = []
exhibits.append(render(V7.v7_where_we_stand(marker="1 / 13"), "01_where_we_stand"))
exhibits.append(render(V7.v7_core_move(marker="2 / 13"), "02_core_move"))
exhibits.append(render(V7.v7_six_lines(marker="3 / 13"), "03_six_lines"))
for i, ln in enumerate(LINES, 1):
    exhibits.append(render(V7.v7_line_roadmap(ln["eyebrow"], ln["title"], ln["aim"], ln["phases"],
                                              results=ln["results"], signal=ln["signal"], marker=ln["marker"]),
                           f"{3+i:02d}_line{i}"))
exhibits.append(render(V7.v7_sales(marker="10 / 13"), "10_sales"))
exhibits.append(render(V7.v7_assessments(marker="11 / 13"), "11_assessments"))
exhibits.append(render(V7.v7_unified(marker="12 / 13"), "12_unified"))
exhibits.append(render(V7.v7_next_steps(marker="13 / 13"), "13_next_steps"))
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
    run(tf.paragraphs[0], "How we productize what works, boost adoption through assessments and sales, and scale delivery",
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
    run(tf.paragraphs[0], "What this plan covers", INK, SERIF, 26, bold=True)
    rows = [
        ("01", "Where we stand", "the portfolio and the momentum behind it", "1"),
        ("02", "The core move", "turn each install into a repeatable product", "2"),
        ("03", "The six lines of action", "the plan, at a glance", "3"),
        ("04", "The plan, line by line", "a 1–3 / 3–6 / 6–12 month roadmap for each line", "4–9"),
        ("05", "Sales & assessments", "the two go-to-market engines, in detail", "10–11"),
        ("06", "The plan, unified", "six lines across three horizons, on one page", "12"),
        ("07", "Next steps", "what I need from you", "13"),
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

out = os.path.join(ROOT, "deck/Advanced-Analytics-Operating-Growth-Plan.pptx")
prs.save(out)
print(f"saved {out}  ·  {len(prs.slides._sldIdLst)} slides")
