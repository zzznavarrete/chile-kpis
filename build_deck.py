import json
import os
import re
import matplotlib.pyplot as plt
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR

# --- Constants & Colors ---
INK = RGBColor(0x1A, 0x1A, 0x18)
SECOND = RGBColor(0x55, 0x53, 0x4D)
MUTED = RGBColor(0x8A, 0x87, 0x7F)
ACCENT = RGBColor(0xB2, 0x18, 0x2B)
PAPER = RGBColor(0xFB, 0xFA, 0xF7)
CALLOUT_BG = RGBColor(0xF5, 0xF4, 0xF1)

def hex_to_rgb(hex_str):
    return RGBColor.from_string(hex_str.lstrip('#').upper())

def set_font(run, name="Arial", size_pt=11, color=INK, bold=False, italic=False):
    run.font.name = name
    run.font.size = Pt(size_pt)
    run.font.color.rgb = color
    run.font.bold = bold
    run.font.italic = italic

def add_line(slide, start_x, start_y, end_x, end_y, color, weight_pt=1.0):
    connector = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(start_x), Inches(start_y), Inches(end_x), Inches(end_y))
    connector.line.color.rgb = color
    connector.line.width = Pt(weight_pt)

def add_text_box(slide, x, y, w, h, text, font_name="Arial", font_size=11, color=INK, bold=False, italic=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    p = tf.paragraphs[0]
    p.alignment = align
    p.text = text
    if p.runs:
        set_font(p.runs[0], font_name, font_size, color, bold, italic)
    return tf

def apply_background(slide):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = PAPER

def add_header_footer(slide, slide_num, kicker="CHILE", title="", subtitle=None):
    apply_background(slide)
    
    # Top rule
    add_line(slide, 0.55, 0.18, 12.78, 0.18, ACCENT, 2.0)
    
    # Kicker
    add_text_box(slide, 0.55, 0.38 - 0.25, 12.0, 0.3, kicker, "Arial", 9, ACCENT, bold=True, anchor=MSO_ANCHOR.BOTTOM)
    
    # Title
    add_text_box(slide, 0.55, 0.58 - 0.3, 12.0, 0.4, title, "Georgia", 22, INK, bold=True, anchor=MSO_ANCHOR.BOTTOM)
    
    # Subtitle
    if subtitle:
        add_text_box(slide, 0.55, 0.80 - 0.2, 12.0, 0.3, subtitle, "Georgia", 14, SECOND, italic=True, anchor=MSO_ANCHOR.BOTTOM)
        
    # Content separator
    add_line(slide, 0.55, 0.95, 12.78, 0.95, MUTED, 0.5)
    
    # Footer separator
    add_line(slide, 0.55, 6.95, 12.78, 6.95, MUTED, 0.5)
    
    # Footer text
    add_text_box(slide, 0.55, 7.10, 4.0, 0.3, "Nicolás Neira Navarrete", "Arial", 9, MUTED, anchor=MSO_ANCHOR.TOP)
    add_text_box(slide, 4.66, 7.10, 4.0, 0.3, "Confidential", "Arial", 9, MUTED, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.TOP)
    add_text_box(slide, 8.78, 7.10, 4.0, 0.3, str(slide_num), "Arial", 9, MUTED, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.TOP)

# --- Parsers ---

def parse_markdown(source):
    lines = [line.strip() for line in source if line.strip()]
    title = ""
    subtitle = ""
    callout = ""
    bullets = []
    refs = []
    
    for line in lines:
        if line.startswith("## ") or line.startswith("### "):
            t = line.lstrip("#").strip()
            if not title:
                title = t
            elif not subtitle:
                subtitle = t
        elif line.startswith("> "):
            callout += line.lstrip(">").strip() + " "
        elif line.startswith("- "):
            bullets.append(line.lstrip("-").strip())
        elif line.startswith("*") and line.endswith("*") and len(line) > 2 and not line.startswith("**"):
            refs.append(line.strip("*"))
        elif line.startswith("**"):
            # treat as bullet if it looks like one, or just ignore for now if not matching bullet rules
            bullets.append(line)
        else:
            bullets.append(line)
    
    # Cleanup callout bold tags
    callout = callout.replace("**", "").strip()
    return {"title": title, "subtitle": subtitle, "callout": callout, "bullets": bullets, "refs": refs}

# --- Generation ---

def generate_charts():
    os.makedirs('deck/tmp_charts', exist_ok=True)
    db = json.load(open('src/main_notebook.ipynb'))
    code_cells = [ "".join(c["source"]) for c in db["cells"] if c["cell_type"] == "code" ]
    full_code = "\n".join(code_cells)
    
    # Inject deck=True and fix functions
    full_code = full_code.replace("mining_deepdive, copper_concentration", "mining_deepdive, mining_deepdive_deck, copper_concentration")
    full_code = full_code.replace("mining_deepdive(", "mining_deepdive_deck(")
    full_code = full_code.replace("fig = margin_crisis_tree(crisis_erosion, crisis_causes, crisis_consequence)", "fig = margin_crisis_tree(crisis_erosion, crisis_causes, crisis_consequence, deck=True)")
    full_code = full_code.replace("fig = capital_pipeline(pipeline_hero, (81, 19), codelco_capex, milestones_2026, capital_takeaway)", "fig = capital_pipeline(pipeline_hero, (81, 19), codelco_capex, milestones_2026, capital_takeaway, deck=True)")
    full_code = full_code.replace("fig = competitive_landscape(patterns, head_start, tiers, window)", "fig = competitive_landscape(patterns, head_start, tiers, window, deck=True)")
    full_code = full_code.replace("fig = market_sizing(sizing_segments, sizing_zoom, sizing_takeaway)", "fig = market_sizing(sizing_segments, sizing_zoom, sizing_takeaway, deck=True)")
    full_code = full_code.replace("fig = moat_core(moat_surface, moat_strata, moat_bedrock, moat_evidence, moat_takeaway)", "fig = moat_core(moat_surface, moat_strata, moat_bedrock, moat_evidence, moat_takeaway, deck=True)")
    full_code = full_code.replace("fig = closing_recommendations(recommendations, closing_word)", "fig = closing_recommendations(recommendations, closing_word, deck=True)")
    
    save_code = """
_chart_idx = globals().get('_chart_idx', 0)
fig = plt.gcf()
fig.set_size_inches(12.8, 6.55)
fig.savefig(f'deck/tmp_charts/chart_{_chart_idx}.png', dpi=200, bbox_inches='tight')
plt.close(fig)
globals()['_chart_idx'] = _chart_idx + 1
"""
    full_code = full_code.replace("plt.show()", save_code)
    
    env = {}
    exec(full_code, env)

def add_cover(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    apply_background(slide)
    add_line(slide, 0.0, 0.18, 13.33, 0.18, ACCENT, 3.0)
    add_text_box(slide, 1.0, 3.0, 10.0, 1.0, "CHILE", "Georgia", 44, INK, bold=True)
    add_text_box(slide, 1.0, 3.8, 10.0, 0.5, "Copper, Concentrators & the Analytics Opportunity", "Georgia", 22, INK)
    add_text_box(slide, 1.0, 4.3, 10.0, 0.5, "A KPI-driven market assessment", "Georgia", 14, SECOND, italic=True)
    add_text_box(slide, 1.0, 6.5, 5.0, 0.5, "Nicolás Neira Navarrete · July 2026", "Arial", 10, MUTED)
    add_text_box(slide, 7.33, 6.5, 5.0, 0.5, "Confidential — For Discussion Purposes Only", "Arial", 10, MUTED, align=PP_ALIGN.RIGHT)

def add_divider(prs, num_str, title, subtitle):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    apply_background(slide)
    
    # Accent bar
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.25), Inches(7.5))
    shape.fill.solid(); shape.fill.fore_color.rgb = ACCENT
    shape.line.fill.background()
    
    add_text_box(slide, 1.0, 3.0, 1.5, 1.0, num_str, "Georgia", 60, MUTED)
    add_text_box(slide, 2.5, 3.3, 9.0, 0.8, title, "Georgia", 28, INK, bold=True)
    add_text_box(slide, 2.5, 4.0, 9.0, 0.5, subtitle, "Georgia", 12, SECOND, italic=True)

def add_chart_slide(prs, slide_num, chart_idx, kicker, title, subtitle=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header_footer(slide, slide_num, kicker, title, subtitle)
    
    img_path = f'deck/tmp_charts/chart_{chart_idx}.png'
    if os.path.exists(img_path):
        # Image rendered to fill content area (1.05 to 6.85, padded 0.4 on sides)
        # Content area w = 12.78 - 0.55 = 12.23 (pad 0.4 -> 11.43)
        # We can just set height to 5.8 (6.85 - 1.05) and let width auto-scale, then center
        pic = slide.shapes.add_picture(img_path, Inches(0.55), Inches(1.05), height=Inches(5.8))
        pic.left = Inches( (13.333 - pic.width.inches) / 2 )

def format_bullet(p, text):
    p.alignment = PP_ALIGN.JUSTIFY
    p.level = 0
    # simple bold parsing
    parts = text.split("**")
    for i, part in enumerate(parts):
        run = p.add_run()
        run.text = part
        set_font(run, "Arial", 11, INK, bold=(i % 2 == 1))

def add_text_slide(prs, slide_num, kicker, title, subtitle, callout, bullets):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header_footer(slide, slide_num, kicker, title, subtitle)
    
    y = 1.15
    if callout:
        # Callout block
        shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(y), Inches(11.68), Inches(0.6))
        shape.fill.solid(); shape.fill.fore_color.rgb = CALLOUT_BG
        shape.line.fill.background()
        
        # Left border
        border = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(y), Inches(0.04), Inches(0.6))
        border.fill.solid(); border.fill.fore_color.rgb = ACCENT
        border.line.fill.background()
        
        tf = shape.text_frame
        tf.margin_left = Inches(0.3)
        p = tf.paragraphs[0]
        p.text = callout
        set_font(p.runs[0], "Arial", 11, INK, italic=True)
        y += 0.8
        
    tb = slide.shapes.add_textbox(Inches(0.8), Inches(y), Inches(11.0), Inches(4.5))
    tf = tb.text_frame
    tf.word_wrap = True
    
    first = True
    for b in bullets:
        if not b.strip(): continue
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        format_bullet(p, b)

def main():
    print("Generating charts...")
    generate_charts()
    
    print("Building deck...")
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    db = json.load(open('src/main_notebook.ipynb'))
    cells = db["cells"]
    
    # 1. Cover
    add_cover(prs)
    
    # 2. Text Agenda
    add_text_slide(prs, 2, "CHILE", "Agenda", "", "", ["Macro Perspective", "Trade & Exports", "GDP Breakdown", "Deep Dive — Mining", "The Concentrator Market", "Conclusions"])
    
    # 3. Divider
    add_divider(prs, "I", "Macro Perspective", "The 30-second view")
    
    # 4. Chart KPI Band (chart 0)
    add_chart_slide(prs, 4, 0, "CHILE · SECTION 1", "Macro Snapshot", "Eight numbers that frame every conversation")
    
    # 5. Text
    md = parse_markdown(cells[4]["source"])
    add_text_slide(prs, 5, "CHILE · SECTION 1", md["title"], md["subtitle"], md["callout"], md["bullets"])
    
    # 6. Divider
    add_divider(prs, "II", "Trade & Exports", "A copper economy, diversifying at the edges")
    
    # 7. Chart 1
    add_chart_slide(prs, 7, 1, "CHILE · SECTION 2", "Export composition")
    
    # 8. Chart 2
    add_chart_slide(prs, 8, 2, "CHILE · SECTION 2", "Trade balance and top partners")
    
    # 9. Text 2-col (using regular text slide for simplicity since it's just bullets)
    md = parse_markdown(cells[9]["source"])
    add_text_slide(prs, 9, "CHILE · SECTION 2", md["title"], "", md["callout"], md["bullets"])
    
    # 10. Divider
    add_divider(prs, "III", "GDP Breakdown", "The bridge from macro to micro")
    
    # 11. Chart 3
    add_chart_slide(prs, 11, 3, "CHILE · SECTION 3", "GDP by sector")
    
    # 12. Text
    md = parse_markdown(cells[12]["source"])
    add_text_slide(prs, 12, "CHILE · SECTION 3", md["title"], "", md["callout"], md["bullets"])
    
    # 13. Divider
    add_divider(prs, "IV", "Deep Dive — Mining", "The single most important variable in the Chilean equation")
    
    # 14. Chart 4
    add_chart_slide(prs, 14, 4, "CHILE · SECTION 4", "Mining deep-dive")
    
    # 15. Text
    md = parse_markdown(cells[15]["source"])
    add_text_slide(prs, 15, "CHILE · SECTION 4", md["title"], "", md["callout"], md["bullets"])
    
    # 16. Divider
    add_divider(prs, "V", "The Concentrator Market", "A practitioner's view of the core opportunity")
    
    # 17. Text
    md = parse_markdown(cells[17]["source"])
    add_text_slide(prs, 17, "CHILE · SECTION 5", md["title"], "", md["callout"], md["bullets"])
    
    # 18. Chart 5
    add_chart_slide(prs, 18, 5, "CHILE · SECTION 5", "Copper production concentration")
    
    # 19. Text
    md = parse_markdown(cells[19]["source"])
    add_text_slide(prs, 19, "CHILE · SECTION 5", md["title"], "", md["callout"], md["bullets"])
    
    # 20. Chart 6
    add_chart_slide(prs, 20, 6, "CHILE · SECTION 5", "Chile's major copper concentrators")
    
    # 21. Text (Cells 21-22)
    md1 = parse_markdown(cells[21]["source"])
    md2 = parse_markdown(cells[22]["source"])
    add_text_slide(prs, 21, "CHILE · SECTION 5", md1["title"], "", md2["callout"], md1["bullets"] + md2["bullets"])
    
    # 22. Text (Cell 23)
    md = parse_markdown(cells[23]["source"])
    add_text_slide(prs, 22, "CHILE · SECTION 5", md["title"], "", md["callout"], md["bullets"])
    
    # 23. Chart 7
    add_chart_slide(prs, 23, 7, "CHILE · SECTION 5", "The margin crisis")
    
    # 24. Text (Cells 25-26)
    md1 = parse_markdown(cells[25]["source"])
    md2 = parse_markdown(cells[26]["source"])
    add_text_slide(prs, 24, "CHILE · SECTION 5", md1["title"], md2["title"], md2["callout"], md1["bullets"] + md2["bullets"])
    
    # 25. Chart 8
    add_chart_slide(prs, 25, 8, "CHILE · SECTION 5", "Capital deployment pipeline")
    
    # 26. Text
    md = parse_markdown(cells[28]["source"])
    add_text_slide(prs, 26, "CHILE · SECTION 5", md["title"], "", md["callout"], md["bullets"])
    
    # 27. Chart 9
    add_chart_slide(prs, 27, 9, "CHILE · SECTION 5", "Market structure")
    
    # 28. Text
    md = parse_markdown(cells[30]["source"])
    add_text_slide(prs, 28, "CHILE · SECTION 5", md["title"], "", md["callout"], md["bullets"])
    
    # 29. Text
    md = parse_markdown(cells[31]["source"])
    add_text_slide(prs, 29, "CHILE · SECTION 5", md["title"], "", md["callout"], md["bullets"])
    
    # 30. Chart 10
    add_chart_slide(prs, 30, 10, "CHILE · SECTION 5", "Competitive landscape")
    
    # 31. Text
    md = parse_markdown(cells[33]["source"])
    add_text_slide(prs, 31, "CHILE · SECTION 5", md["title"], "", md["callout"], md["bullets"])
    
    # 32. Text
    md = parse_markdown(cells[34]["source"])
    add_text_slide(prs, 32, "CHILE · SECTION 5", md["title"], "", md["callout"], md["bullets"])
    
    # 33. Chart 11
    add_chart_slide(prs, 33, 11, "CHILE · SECTION 5", "Market sizing")
    
    # 34. Text
    md = parse_markdown(cells[36]["source"])
    add_text_slide(prs, 34, "CHILE · SECTION 5", md["title"], "", md["callout"], md["bullets"])
    
    # 35. Text
    md = parse_markdown(cells[37]["source"])
    add_text_slide(prs, 35, "CHILE · SECTION 5", md["title"], "", md["callout"], md["bullets"])
    
    # 36. Chart 12
    add_chart_slide(prs, 36, 12, "CHILE · SECTION 5", "Geographic hourglass")
    
    # 37. Text
    md = parse_markdown(cells[39]["source"])
    add_text_slide(prs, 37, "CHILE · SECTION 5", md["title"], "", md["callout"], md["bullets"])
    
    # 38. Text
    md = parse_markdown(cells[40]["source"])
    add_text_slide(prs, 38, "CHILE · SECTION 5", md["title"], "", md["callout"], md["bullets"])
    
    # 39. Chart 13
    add_chart_slide(prs, 39, 13, "CHILE · SECTION 5", "The real moat")
    
    # 40. Text
    md = parse_markdown(cells[42]["source"])
    add_text_slide(prs, 40, "CHILE · SECTION 5", md["title"], "", md["callout"], md["bullets"])
    
    # 41. Divider
    add_divider(prs, "VI", "Conclusions", "Where the money actually flows")
    
    # 42. Chart 14
    add_chart_slide(prs, 42, 14, "CHILE · SECTION 6", "Closing recommendations")
    
    # 43. Text
    md = parse_markdown(cells[45]["source"])
    add_text_slide(prs, 43, "CHILE · SECTION 6", md["title"], "", md["callout"], md["bullets"])
    
    # 44. Back Cover
    add_cover(prs) # Reuse cover for back cover
    
    os.makedirs('deck', exist_ok=True)
    prs.save('deck/Chile-Copper-Concentrator-Analytics.pptx')
    print("Saved to deck/Chile-Copper-Concentrator-Analytics.pptx")

if __name__ == "__main__":
    main()
