#!/usr/bin/env python3
"""Builds the Eclipse fundraising pitch deck.

Run: python3 pitch/build_deck.py
Output: pitch/Eclipse_Pitch_Deck.pptx

Anything marked [TBD] is a fact we do not have yet. Replace it with real
numbers and names before the deck goes to any investor, grant body or donor.
"""
import os
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "Eclipse_Pitch_Deck.pptx")

NAVY = RGBColor(0x0B, 0x1F, 0x3A)
TEAL = RGBColor(0x14, 0xB8, 0xA6)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
INK = RGBColor(0x1F, 0x29, 0x37)
MUTED = RGBColor(0x64, 0x74, 0x8B)
LIGHT = RGBColor(0xF1, 0xF5, 0xF9)
AMBER = RGBColor(0xF5, 0x9E, 0x0B)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]


def box(slide, x, y, w, h, fill=None, line=None):
    shp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill is None:
        shp.fill.background()
    else:
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill
    if line is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = line
    shp.shadow.inherit = False
    return shp


def text(slide, x, y, w, h, body, size=18, color=INK, bold=False, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    lines = body if isinstance(body, list) else [body]
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        run = p.add_run()
        run.text = line
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.color.rgb = color
        run.font.name = "Calibri"
        p.space_after = Pt(8)
    return tb


def bullets(slide, x, y, w, h, items, size=20, color=INK):
    return text(slide, x, y, w, h, [f"•  {i}" for i in items], size=size, color=color)


def header(slide, title, kicker=None):
    box(slide, 0, 0, 13.333, 0.12, fill=TEAL)
    if kicker:
        text(slide, 0.7, 0.45, 12, 0.4, kicker.upper(), size=12, color=TEAL, bold=True)
    text(slide, 0.7, 0.8, 12, 1.0, title, size=32, color=NAVY, bold=True)


def footer(slide, n):
    text(slide, 0.7, 7.0, 8, 0.3, "Eclipse · Confidential · Draft", size=10, color=MUTED)
    text(slide, 11.9, 7.0, 0.8, 0.3, str(n), size=10, color=MUTED, align=PP_ALIGN.RIGHT)


def new_slide():
    return prs.slides.add_slide(BLANK)


n = 0

# 1. Title
s = new_slide(); n += 1
box(s, 0, 0, 13.333, 7.5, fill=NAVY)
box(s, 0.7, 2.9, 0.12, 1.6, fill=TEAL)
text(s, 1.1, 2.7, 11, 1.2, "Eclipse", size=60, color=WHITE, bold=True)
text(s, 1.1, 3.8, 11, 0.8, "[One-line description of what Eclipse does and for whom]",
     size=24, color=TEAL)
text(s, 1.1, 6.4, 11, 0.5, "Fundraising pitch · [Month Year] · [Contact name, email]",
     size=14, color=WHITE)

# 2. Problem
s = new_slide(); n += 1
header(s, "The problem [TBD: state the problem in one sentence]", "Problem")
bullets(s, 0.7, 2.0, 11.5, 4.5, [
    "[TBD: who has the problem, and how often]",
    "[TBD: what they do today and why it fails]",
    "[TBD: what it costs them in time or money]",
], size=22)
footer(s, n)

# 3. Solution
s = new_slide(); n += 1
header(s, "Eclipse solves it by [TBD: core promise]", "Solution")
bullets(s, 0.7, 2.0, 11.5, 4.5, [
    "[TBD: the first thing a user does with Eclipse]",
    "[TBD: the outcome they get, in their words]",
    "[TBD: why it works where existing options do not]",
], size=22)
footer(s, n)

# 4. Product
s = new_slide(); n += 1
header(s, "How it works", "Product")
steps = ["1  Sign up", "2  Core action", "3  Outcome"]
for i, label in enumerate(steps):
    x = 0.7 + i * 4.1
    box(s, x, 2.3, 3.6, 2.2, fill=LIGHT)
    text(s, x + 0.2, 2.5, 3.2, 1.8, label + "\n[TBD: one line]", size=18, color=NAVY,
         bold=False, anchor=MSO_ANCHOR.MIDDLE)
text(s, 0.7, 5.0, 12, 0.8, "[TBD: screenshot or product demo link]", size=16, color=MUTED)
footer(s, n)

# 5. Market
s = new_slide(); n += 1
header(s, "A worldwide market [TBD: market size with source]", "Market")
cols = [("TAM", "[TBD]"), ("SAM", "[TBD]"), ("SOM", "[TBD]")]
for i, (k, v) in enumerate(cols):
    x = 0.7 + i * 4.1
    box(s, x, 2.3, 3.6, 2.6, fill=LIGHT)
    text(s, x, 2.5, 3.6, 0.6, k, size=18, color=TEAL, bold=True, align=PP_ALIGN.CENTER)
    text(s, x, 3.2, 3.6, 1.2, v, size=36, color=NAVY, bold=True, align=PP_ALIGN.CENTER)
text(s, 0.7, 5.3, 12, 1.0, "Sources: [TBD]. Cite every number on this slide.", size=14, color=MUTED)
footer(s, n)

# 6. Traction
s = new_slide(); n += 1
header(s, "Traction [TBD: strongest number first]", "Traction")
stats = [("Users", "[TBD]"), ("Revenue to date", "[TBD]"), ("Growth", "[TBD]% MoM")]
for i, (k, v) in enumerate(stats):
    x = 0.7 + i * 4.1
    box(s, x, 2.3, 3.6, 2.6, fill=LIGHT)
    text(s, x, 2.5, 3.6, 0.6, k, size=18, color=TEAL, bold=True, align=PP_ALIGN.CENTER)
    text(s, x, 3.2, 3.6, 1.2, v, size=36, color=NAVY, bold=True, align=PP_ALIGN.CENTER)
text(s, 0.7, 5.3, 12, 1.0, "[TBD: a customer quote or logo, if we have one]", size=16, color=MUTED)
footer(s, n)

# 7. Business model
s = new_slide(); n += 1
header(s, "How we make money [TBD: model and price]", "Business model")
bullets(s, 0.7, 2.0, 11.5, 4.5, [
    "[TBD: primary revenue stream and price]",
    "[TBD: secondary stream, if any]",
    "[TBD: unit economics: cost to acquire a user vs. what they pay]",
], size=22)
footer(s, n)

# 8. Competition
s = new_slide(); n += 1
header(s, "Competition", "Competition")
bullets(s, 0.7, 2.0, 11.5, 4.5, [
    "[TBD: direct competitor 1 and its weakness]",
    "[TBD: direct competitor 2 and its weakness]",
    "[TBD: the status quo, e.g. spreadsheets or manual work]",
    "Our edge: [TBD, one sentence]",
], size=22)
footer(s, n)

# 9. Team
s = new_slide(); n += 1
header(s, "Team", "Team")
for i in range(3):
    x = 0.7 + i * 4.1
    box(s, x, 2.3, 3.6, 3.0, fill=LIGHT)
    text(s, x + 0.2, 2.5, 3.2, 2.6,
         ["[TBD: name]", "[TBD: role]", "[TBD: one relevant credential]"],
         size=18, color=NAVY)
footer(s, n)

# 10. Ask
s = new_slide(); n += 1
header(s, "The ask: $1,000,000", "Ask")
text(s, 0.7, 2.0, 12, 1.0, "Proposed use of funds (draft, to be confirmed):", size=20, color=INK)
uses = [("Product and engineering", "40%"), ("Growth and marketing", "30%"),
        ("Operations, legal and compliance", "20%"), ("Reserve", "10%")]
for i, (label, pct) in enumerate(uses):
    y = 2.9 + i * 0.85
    text(s, 0.7, y, 8, 0.6, label, size=20, color=INK)
    text(s, 9.0, y, 3.5, 0.6, pct, size=20, color=NAVY, bold=True, align=PP_ALIGN.RIGHT)
text(s, 0.7, 6.3, 12, 0.5, "Raised through donations, pre-orders, grants and investment. Equity offers subject to legal review per country.",
     size=13, color=MUTED)
footer(s, n)

# 11. Milestones
s = new_slide(); n += 1
header(s, "What $1M gets us", "Milestones")
bullets(s, 0.7, 2.0, 11.5, 4.5, [
    "[TBD: milestone 1, with a measurable target]",
    "[TBD: milestone 2]",
    "[TBD: milestone 3, the point where the next round makes sense]",
], size=22)
footer(s, n)

# 12. Closing
s = new_slide(); n += 1
box(s, 0, 0, 13.333, 7.5, fill=NAVY)
text(s, 1.1, 2.6, 11, 1.2, "Help us reach $1M", size=48, color=WHITE, bold=True)
text(s, 1.1, 3.8, 11, 0.8, "[Call to action: donate, pre-order, or introduce us to a funder]",
     size=22, color=TEAL)
text(s, 1.1, 6.2, 11, 0.5, "[Name] · [email] · [website]", size=16, color=WHITE)

prs.save(OUT)
print(f"Wrote {OUT} ({n} slides)")
