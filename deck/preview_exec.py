#!/usr/bin/env python3
"""Rough rasteriser for the exec deck's native slides (no LibreOffice on this
machine). Reads real shape geometry from the pptx and draws rects, pictures and
word-wrapped text with the actual system fonts, so overflow/overlap is visible."""
import io, os, sys
from pptx import Presentation
from pptx.util import Emu
from PIL import Image, ImageDraw, ImageFont

ROOT = "/Users/nicolasnn/Training (study)/code/chile-kpis"
PPTX = os.path.join(ROOT, "deck/Chile-Copper-Concentrator-Analytics-Exec.pptx")
OUT  = os.path.join(ROOT, "deck/assets_exec/preview")
os.makedirs(OUT, exist_ok=True)
DPI = 110  # px per inch

FONTDIR = "/System/Library/Fonts/Supplemental"
def font_for(name, size, bold, italic):
    fam = "Georgia" if (name or "").startswith("Georgia") else "Arial"
    suffix = ""
    if bold and italic: suffix = " Bold Italic"
    elif bold:          suffix = " Bold"
    elif italic:        suffix = " Italic"
    path = os.path.join(FONTDIR, f"{fam}{suffix}.ttf")
    if not os.path.exists(path):
        path = os.path.join(FONTDIR, f"{fam}.ttf")
    return ImageFont.truetype(path, int(round(size * DPI / 72)))

def px(emu): return int(round(Emu(emu).inches * DPI))

prs = Presentation(PPTX)
targets = [int(a) for a in sys.argv[1:]] or [0, 2, 15, 16]
for idx in targets:
    slide = prs.slides[idx]
    W, H = px(prs.slide_width), px(prs.slide_height)
    img = Image.new("RGB", (W, H), "#fbfaf7")
    drw = ImageDraw.Draw(img)
    for shp in slide.shapes:
        x, y = px(shp.left), px(shp.top)
        w, h = px(shp.width), px(shp.height)
        if shp.shape_type == 13:                      # picture
            blob = shp.image.blob
            pic = Image.open(io.BytesIO(blob)).convert("RGB").resize((max(w,1), max(h,1)))
            img.paste(pic, (x, y))
            continue
        if shp.has_text_frame and shp.text_frame.text.strip():
            ty = y
            for para in shp.text_frame.paragraphs:
                runs = [(r.text, r.font) for r in para.runs if r.text]
                if not runs:
                    ty += 6; continue
                # measure & wrap: greedy by words across runs (approximate)
                segs = []
                for text, f in runs:
                    fnt = font_for(f.name, (f.size.pt if f.size else 14),
                                   bool(f.bold), bool(f.italic))
                    col = "#%02x%02x%02x" % f.color.rgb if f.color and f.color.type is not None else "#1a1a18"
                    segs.append((text, fnt, col))
                line_h = max(f.getbbox("Ag")[3] for _, f, _ in segs) + 2
                # right-aligned single-line shortcut
                total_w = sum(d.textlength(t, font=f) for (t, f, _), d in [(s, drw) for s in segs])
                if para.alignment is not None and str(para.alignment).startswith("RIGHT"):
                    tx = x + w - total_w
                else:
                    tx = x
                cx, cy = tx, ty
                for text, fnt, col in segs:
                    for word in text.split(" "):
                        wtxt = word + " "
                        wl = drw.textlength(wtxt, font=fnt)
                        if cx + wl > x + w + 2 and cx > tx:
                            cx = x; cy += line_h
                        drw.text((cx, cy), wtxt, font=fnt, fill=col)
                        cx += wl
                ty = cy + line_h + 2
        elif shp.shape_type == 1:                     # plain rect
            try:
                col = "#%02x%02x%02x" % shp.fill.fore_color.rgb
            except Exception:
                col = None
            if col:
                drw.rectangle([x, y, x + max(w,1), y + max(h,1)], fill=col)
    p = os.path.join(OUT, f"slide{idx:02d}.png")
    img.save(p)
    print("wrote", p)
