#!/usr/bin/env python3
"""
Build a styled 28-slide consolidated DevOps training deck with python-pptx.

Output: slides/pptx/00-devops-consolidated.pptx (overwrite)

Design:
  - Light theme (white / #f5f4ff), indigo accents
  - Layout A (Visual-First) for hero/title/journey slides
  - Layout C (Card Grid) for concept slides
  - Section dividers: full-bleed indigo with hero emoji
  - Hybrid animations: fade for text, fly-in-from-bottom for cards/icons
  - 16:9 widescreen (13.33in x 7.5in)
"""

import os
import copy

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

# ---------------------------------------------------------------------------
# Colour constants
# ---------------------------------------------------------------------------
INDIGO       = RGBColor(0x4F, 0x46, 0xE5)
INDIGO_MID   = RGBColor(0x81, 0x8C, 0xF8)
INDIGO_PALE  = RGBColor(0xED, 0xE9, 0xFE)
INDIGO_MUTED = RGBColor(0xC4, 0xB5, 0xFD)
WHITE        = RGBColor(0xFF, 0xFF, 0xFF)
HEADING_TXT  = RGBColor(0x1E, 0x1B, 0x4B)
BODY_TXT     = RGBColor(0x4B, 0x55, 0x63)
GREY_TXT     = RGBColor(0x9C, 0xA3, 0xAF)
SLIDE_BG     = RGBColor(0xF5, 0xF4, 0xFF)

# ---------------------------------------------------------------------------
# Paths / geometry
# ---------------------------------------------------------------------------
HERE     = os.path.dirname(os.path.abspath(__file__))
PPTX_DIR = os.path.join(HERE, "slides", "pptx")
OUT_PATH = os.path.join(PPTX_DIR, "00-devops-consolidated.pptx")

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)


# ---------------------------------------------------------------------------
# Core helpers
# ---------------------------------------------------------------------------
def blank_slide(prs, bg_color=SLIDE_BG):
    """Add a blank-layout slide with a solid background fill."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = bg_color
    return slide


def add_textbox(slide, text, x, y, w, h, *, font_size=18, bold=False,
                color=BODY_TXT, align=PP_ALIGN.LEFT, italic=False,
                anchor=MSO_ANCHOR.TOP):
    """Add a transparent textbox with a single paragraph run."""
    box = slide.shapes.add_textbox(x, y, w, h)
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = Pt(4)
    tf.margin_right = Pt(4)
    tf.margin_top = Pt(2)
    tf.margin_bottom = Pt(2)
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    f = run.font
    f.size = Pt(font_size)
    f.bold = bold
    f.italic = italic
    f.color.rgb = color
    return box


def add_rounded_rect(slide, x, y, w, h, fill_color, *, line_color=None,
                     line_width=1.0, radius=0.12):
    """Add a rounded rectangle shape with optional border and corner radius."""
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if line_color is None:
        shape.line.fill.background()
    else:
        shape.line.color.rgb = line_color
        shape.line.width = Pt(line_width)
    shape.shadow.inherit = False
    # adjust corner radius
    try:
        shape.adjustments[0] = radius
    except Exception:
        pass
    return shape


def set_shape_text(shape, text, *, font_size=18, bold=False, color=BODY_TXT,
                   align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE):
    """Set (multi-paragraph) text on a shape. Newlines create paragraphs."""
    tf = shape.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = Pt(8)
    tf.margin_right = Pt(8)
    tf.margin_top = Pt(6)
    tf.margin_bottom = Pt(6)
    lines = text.split("\n")
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        run = p.add_run()
        run.text = line
        f = run.font
        f.size = Pt(font_size)
        f.bold = bold
        f.color.rgb = color
    return shape


# ---------------------------------------------------------------------------
# Animation helpers (raw DrawingML timing XML injected into the slide)
# ---------------------------------------------------------------------------
def _ensure_shape_id(shape):
    return shape.shape_id


def _timing_xml_for(effects):
    """
    Build a <p:timing> block containing a sequence of entrance effects.
    `effects` is a list of dicts: {spid, kind, direction, delay}.
      kind = "fade" | "flyIn"
    Effects fire on the main sequence, each after `delay` ms (indefinite click 0).
    """
    par_blocks = []
    for eff in effects:
        spid = eff["spid"]
        delay = eff.get("delay", 0)
        if eff["kind"] == "fade":
            # Fade entrance (preset 10 subtype 0 = "Fade")
            effect = (
                '<p:animEffect transition="in" filter="fade">'
                '<p:cBhvr>'
                '<p:cTn id="{cid}" dur="500"/>'
                '<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>'
                '</p:cBhvr>'
                '</p:animEffect>'
            ).format(cid="__CID__", spid=spid)
            set_block = (
                '<p:set>'
                '<p:cBhvr>'
                '<p:cTn id="{cid}" dur="1" fill="hold">'
                '<p:stCondLst><p:cond delay="0"/></p:stCondLst>'
                '</p:cTn>'
                '<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>'
                '<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst>'
                '</p:cBhvr>'
                '<p:to><p:strVal val="visible"/></p:to>'
                '</p:set>'
            ).format(cid="__CID__", spid=spid)
            inner = set_block + effect
            preset = 'presetID="10" presetClass="entr" presetSubtype="0"'
        else:
            # Fly-in from bottom (preset 4 subtype 8 = "From Bottom")
            dir_map = {
                "fromBottom": ("0", "3E10000"),   # x-off 0, y-off big +
                "fromLeft":   ("-3E10000", "0"),
                "fromRight":  ("3E10000", "0"),
                "fromTop":    ("0", "-3E10000"),
            }
            subtype_map = {"fromBottom": 8, "fromLeft": 4,
                           "fromRight": 2, "fromTop": 1}
            direction = eff.get("direction", "fromBottom")
            xoff, yoff = dir_map.get(direction, dir_map["fromBottom"])
            subtype = subtype_map.get(direction, 8)
            set_block = (
                '<p:set>'
                '<p:cBhvr>'
                '<p:cTn id="{cid}" dur="1" fill="hold">'
                '<p:stCondLst><p:cond delay="0"/></p:stCondLst>'
                '</p:cTn>'
                '<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>'
                '<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst>'
                '</p:cBhvr>'
                '<p:to><p:strVal val="visible"/></p:to>'
                '</p:set>'
            ).format(cid="__CID__", spid=spid)
            anim = (
                '<p:anim calcmode="lin" valueType="num">'
                '<p:cBhvr additive="base">'
                '<p:cTn id="{cid}" dur="500" fill="hold"/>'
                '<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>'
                '<p:attrNameLst><p:attrName>ppt_x</p:attrName></p:attrNameLst>'
                '</p:cBhvr>'
                '<p:tavLst>'
                '<p:tav tm="0"><p:val><p:strVal val="{fx}"/></p:val></p:tav>'
                '<p:tav tm="100000"><p:val><p:strVal val="#ppt_x"/></p:val></p:tav>'
                '</p:tavLst>'
                '</p:anim>'
                '<p:anim calcmode="lin" valueType="num">'
                '<p:cBhvr additive="base">'
                '<p:cTn id="{cid}" dur="500" fill="hold"/>'
                '<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>'
                '<p:attrNameLst><p:attrName>ppt_y</p:attrName></p:attrNameLst>'
                '</p:cBhvr>'
                '<p:tavLst>'
                '<p:tav tm="0"><p:val><p:strVal val="{fy}"/></p:val></p:tav>'
                '<p:tav tm="100000"><p:val><p:strVal val="#ppt_y"/></p:val></p:tav>'
                '</p:tavLst>'
                '</p:anim>'
            ).format(cid="__CID__", spid=spid,
                     fx="0.5+#ppt_w/2" if xoff == "0" else ("0-#ppt_w/2" if xoff.startswith("-") else "1+#ppt_w/2"),
                     fy="1+#ppt_h/2" if yoff == "3E10000" else ("0-#ppt_h/2" if yoff.startswith("-") else "0.5"))
            inner = set_block + anim
            preset = 'presetID="4" presetClass="entr" presetSubtype="{}"'.format(subtype)

        par = (
            '<p:par>'
            '<p:cTn id="__CID__" presetClass="entr" fill="hold">'
            '<p:stCondLst><p:cond delay="{delay}"/></p:stCondLst>'
            '<p:childTnLst>'
            '<p:par>'
            '<p:cTn id="__CID__" {preset} fill="hold" grpId="0" nodeType="afterEffect">'
            '<p:stCondLst><p:cond delay="0"/></p:stCondLst>'
            '<p:childTnLst>{inner}</p:childTnLst>'
            '</p:cTn>'
            '</p:par>'
            '</p:childTnLst>'
            '</p:cTn>'
            '</p:par>'
        ).format(delay=delay, preset=preset, inner=inner)
        par_blocks.append(par)

    seq_children = "".join(par_blocks)
    timing = (
        '<p:timing xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" '
        'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
        '<p:tnLst>'
        '<p:par>'
        '<p:cTn id="__CID__" dur="indefinite" restart="never" nodeType="tmRoot">'
        '<p:childTnLst>'
        '<p:seq concurrent="1" nextAc="seek">'
        '<p:cTn id="__CID__" dur="indefinite" nodeType="mainSeq">'
        '<p:childTnLst>{seq}</p:childTnLst>'
        '</p:cTn>'
        '<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
        '<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst>'
        '</p:seq>'
        '</p:childTnLst>'
        '</p:cTn>'
        '</p:par>'
        '</p:tnLst>'
        '</p:timing>'
    ).format(seq=seq_children)
    return timing


# Accumulate pending animation effects per slide, flush at end.
_PENDING = {}


def _register(slide, shape, kind, direction=None, delay_ms=0):
    key = id(slide)
    _PENDING.setdefault(key, {"slide": slide, "effects": []})
    _PENDING[key]["effects"].append({
        "spid": _ensure_shape_id(shape),
        "kind": kind,
        "direction": direction,
        "delay": delay_ms,
    })


def add_fade_animation(slide, shape, delay_ms=0):
    _register(slide, shape, "fade", delay_ms=delay_ms)


def add_fly_in_animation(slide, shape, direction="fromBottom", delay_ms=0):
    _register(slide, shape, "flyIn", direction=direction, delay_ms=delay_ms)


def _flush_animations():
    """Serialize all registered animations into each slide's timing tree."""
    from lxml import etree
    for key, entry in _PENDING.items():
        slide = entry["slide"]
        effects = entry["effects"]
        if not effects:
            continue
        xml = _timing_xml_for(effects)
        timing_el = etree.fromstring(xml)
        # Re-number every cTn id uniquely (must be unique ints within slide)
        cid = 2
        for node in timing_el.iter():
            if node.tag == qn("p:cTn"):
                node.set("id", str(cid))
                cid += 1
        # append timing after cSld/clrMapOvr/transition (as last child of sld)
        sld = slide._element
        existing = sld.find(qn("p:timing"))
        if existing is not None:
            sld.remove(existing)
        sld.append(timing_el)
    _PENDING.clear()


# ---------------------------------------------------------------------------
# Composite helpers
# ---------------------------------------------------------------------------
def add_headline(slide, text, *, size=30):
    return add_textbox(slide, text, Inches(0.7), Inches(0.45),
                       Inches(11.93), Inches(0.9),
                       font_size=size, bold=True, color=HEADING_TXT,
                       align=PP_ALIGN.LEFT)


def add_emoji(slide, emoji, x, y, w, h, size, color=None, align=PP_ALIGN.CENTER):
    box = add_textbox(slide, emoji, x, y, w, h, font_size=size,
                      color=(color or HEADING_TXT), align=align,
                      anchor=MSO_ANCHOR.MIDDLE)
    return box


def card(slide, x, y, w, h, emoji, title, body, *, emoji_size=34,
         title_size=16, body_size=12, fill=INDIGO_PALE):
    """Draw an icon card: rounded rect with emoji, title, body."""
    rect = add_rounded_rect(slide, x, y, w, h, fill,
                            line_color=INDIGO_MUTED, line_width=1.0)
    # emoji
    add_textbox(slide, emoji, x, y + Inches(0.18), w, Inches(0.7),
                font_size=emoji_size, align=PP_ALIGN.CENTER,
                anchor=MSO_ANCHOR.MIDDLE)
    # title
    add_textbox(slide, title, x + Inches(0.1), y + Inches(0.92),
                w - Inches(0.2), Inches(0.55),
                font_size=title_size, bold=True, color=HEADING_TXT,
                align=PP_ALIGN.CENTER)
    # body
    add_textbox(slide, body, x + Inches(0.15), y + Inches(1.45),
                w - Inches(0.3), h - Inches(1.55),
                font_size=body_size, color=BODY_TXT, align=PP_ALIGN.CENTER)
    return rect


def pill(slide, x, y, w, h, text, *, fill=INDIGO, txt=WHITE, size=14):
    shape = add_rounded_rect(slide, x, y, w, h, fill, radius=0.5)
    set_shape_text(shape, text, font_size=size, bold=True, color=txt,
                   align=PP_ALIGN.CENTER)
    return shape


def arrow(slide, x, y, w, h, color=INDIGO_MID):
    a = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, x, y, w, h)
    a.fill.solid()
    a.fill.fore_color.rgb = color
    a.line.fill.background()
    a.shadow.inherit = False
    return a


def section_divider(prs, emoji, title, subtitle):
    """Full-bleed indigo divider slide with hero emoji + white title."""
    slide = blank_slide(prs, bg_color=INDIGO)
    # hero emoji, top third
    e = add_emoji(slide, emoji, Inches(0), Inches(1.3), SLIDE_W, Inches(2.0),
                  size=100, color=WHITE)
    # title
    t = add_textbox(slide, title, Inches(0.5), Inches(3.5), Inches(12.33),
                    Inches(1.1), font_size=42, bold=True, color=WHITE,
                    align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    # subtitle
    s = add_textbox(slide, subtitle, Inches(0.5), Inches(4.7), Inches(12.33),
                    Inches(0.8), font_size=20, color=INDIGO_PALE,
                    align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    add_fade_animation(slide, e, delay_ms=0)
    add_fly_in_animation(slide, t, direction="fromBottom", delay_ms=400)
    add_fade_animation(slide, s, delay_ms=800)
    return slide


# ---------------------------------------------------------------------------
# Layout helpers for card rows
# ---------------------------------------------------------------------------
def row_positions(n, *, top=Inches(1.9), height=Inches(3.4),
                  margin=Inches(0.7), gap=Inches(0.4)):
    total_w = SLIDE_W - 2 * margin
    gap_total = gap * (n - 1)
    card_w = (total_w - gap_total) / n
    xs = [margin + i * (card_w + gap) for i in range(n)]
    return xs, card_w, top, height


# ---------------------------------------------------------------------------
# Slide builders
# ---------------------------------------------------------------------------
def build(prs):
    titles = []

    # ---- SLIDE 1 — Master Title (Layout A) -------------------------------
    s = blank_slide(prs)
    hero = add_emoji(s, "\u221E", Inches(0), Inches(0.9), SLIDE_W, Inches(2.4),
                     size=140, color=INDIGO)
    title = add_textbox(s, "DevOps Training", Inches(0.5), Inches(3.5),
                        Inches(12.33), Inches(1.0), font_size=44, bold=True,
                        color=HEADING_TXT, align=PP_ALIGN.CENTER,
                        anchor=MSO_ANCHOR.MIDDLE)
    sub = add_textbox(s, "SAP Scholar Program \u00B7 Aug 28, 2026",
                      Inches(0.5), Inches(4.55), Inches(12.33), Inches(0.6),
                      font_size=20, color=INDIGO_MID, align=PP_ALIGN.CENTER,
                      anchor=MSO_ANCHOR.MIDDLE)
    tag = add_textbox(s, "From code to monitored production \u2014 one day.",
                      Inches(0.5), Inches(5.2), Inches(12.33), Inches(0.6),
                      font_size=16, italic=True, color=BODY_TXT,
                      align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    add_fade_animation(s, hero, 0)
    add_fly_in_animation(s, title, "fromBottom", 400)
    add_fade_animation(s, sub, 800)
    add_fade_animation(s, tag, 1100)
    titles.append("1  Master Title \u2014 DevOps Training")

    # ---- SLIDE 2 — Dev vs Ops Silos (Layout C) ---------------------------
    s = blank_slide(prs)
    add_headline(s, "The Problem: Dev vs Ops Silos")
    left = card(s, Inches(1.0), Inches(2.0), Inches(4.3), Inches(3.0),
                "\U0001F4BB", "DEV",
                "Wants to ship fast.\nChange is progress.")
    mid = add_emoji(s, "\u2694\uFE0F", Inches(5.55), Inches(2.6),
                    Inches(2.23), Inches(1.6), size=52, color=INDIGO)
    right = card(s, Inches(8.0), Inches(2.0), Inches(4.3), Inches(3.0),
                 "\U0001F5A5\uFE0F", "OPS",
                 "Wants stability.\nNo change = no risk.")
    quote = add_textbox(s, "\u201CIt worked on my machine.\u201D",
                        Inches(0.7), Inches(5.4), Inches(11.93), Inches(0.7),
                        font_size=20, italic=True, color=INDIGO,
                        align=PP_ALIGN.CENTER)
    add_fly_in_animation(s, left, "fromLeft", 0)
    add_fade_animation(s, mid, 400)
    add_fly_in_animation(s, right, "fromRight", 200)
    add_fade_animation(s, quote, 900)
    titles.append("2  Dev vs Ops Silos")

    # ---- SLIDE 3 — DevOps Culture Pillars (Layout C) ---------------------
    s = blank_slide(prs)
    add_headline(s, "DevOps is Culture First")
    xs, cw, top, ch = row_positions(4)
    data = [
        ("\U0001F91D", "Collaboration", "Dev and Ops share goals"),
        ("\U0001F916", "Automation", "Script everything repeated"),
        ("\u26A1", "Fast Feedback", "Minutes not weeks"),
        ("\U0001F4C8", "Improvement", "Every cycle better"),
    ]
    for i, (emo, t, b) in enumerate(data):
        c = card(s, xs[i], top, cw, ch, emo, t, b)
        add_fly_in_animation(s, c, "fromBottom", 200 * i)
    titles.append("3  DevOps Culture Pillars")

    # ---- SLIDE 4 — Infinity Loop (Layout A) ------------------------------
    s = blank_slide(prs)
    add_headline(s, "The DevOps Lifecycle")
    # two overlapping ovals forming an infinity shape
    ovl = slide_oval(s, Inches(2.4), Inches(2.4), Inches(4.6), Inches(2.9),
                     INDIGO)
    ovr = slide_oval(s, Inches(6.3), Inches(2.4), Inches(4.6), Inches(2.9),
                     INDIGO_MID)
    dev_lbl = add_textbox(s, "DEV\nPlan \u2192 Code \u2192 Build \u2192 Test",
                          Inches(2.4), Inches(3.3), Inches(4.6), Inches(1.1),
                          font_size=14, bold=True, color=INDIGO,
                          align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    ops_lbl = add_textbox(s, "OPS\nDeploy \u2192 Release \u2192 Operate \u2192 Monitor",
                          Inches(6.3), Inches(3.3), Inches(4.6), Inches(1.1),
                          font_size=14, bold=True, color=INDIGO_MID,
                          align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    foot = add_textbox(s, "It's a loop, not a line.", Inches(0.7),
                       Inches(5.7), Inches(11.93), Inches(0.7),
                       font_size=18, italic=True, color=BODY_TXT,
                       align=PP_ALIGN.CENTER)
    add_fade_animation(s, ovl, 0)
    add_fade_animation(s, ovr, 200)
    add_fly_in_animation(s, dev_lbl, "fromBottom", 500)
    add_fly_in_animation(s, ops_lbl, "fromBottom", 700)
    add_fade_animation(s, foot, 1000)
    titles.append("4  Infinity Loop \u2014 Lifecycle")

    # ---- SLIDE 5 — Git Section Title -------------------------------------
    section_divider(prs, "\U0001F33F", "Git in DevOps",
                    "The single source of truth")
    titles.append("5  Section: Git in DevOps")

    # ---- SLIDE 6 — Git is the Source of Truth (Layout C) -----------------
    s = blank_slide(prs)
    add_headline(s, "Git is the Single Source of Truth")
    xs, cw, top, ch = row_positions(3)
    data = [
        ("\U0001F4C1", "Every change tracked", "Full history, blame, rollback"),
        ("\U0001F500", "Branches = experiments", "Isolate features safely"),
        ("\u2705", "Merge = approval", "Code review built in"),
    ]
    for i, (emo, t, b) in enumerate(data):
        c = card(s, xs[i], top, cw, ch, emo, t, b)
        add_fly_in_animation(s, c, "fromBottom", 200 * i)
    titles.append("6  Git is the Source of Truth")

    # ---- SLIDE 7 — Push Triggers the Pipeline (Layout A) -----------------
    s = blank_slide(prs)
    add_headline(s, "A Push Triggers Everything")
    steps = ["git push", "CI runs", "Tests pass", "Deploy"]
    pill_w, pill_h = Inches(2.3), Inches(1.0)
    gap = Inches(0.5)
    total = pill_w * 4 + gap * 3
    startx = (SLIDE_W - total) / 2
    y = Inches(3.1)
    for i, txt in enumerate(steps):
        px = startx + i * (pill_w + gap)
        p = pill(s, px, y, pill_w, pill_h, txt, size=16)
        add_fade_animation(s, p, 400 * i)
        if i < 3:
            ax = px + pill_w + Emu(int((gap - Inches(0.35)) / 2))
            a = arrow(s, ax, y + Inches(0.32), Inches(0.35), Inches(0.36))
            add_fade_animation(s, a, 400 * i + 200)
    foot = add_textbox(s, "Your commit is the starting gun.", Inches(0.7),
                       Inches(5.0), Inches(11.93), Inches(0.7),
                       font_size=18, italic=True, color=BODY_TXT,
                       align=PP_ALIGN.CENTER)
    add_fade_animation(s, foot, 1800)
    titles.append("7  Push Triggers the Pipeline")

    # ---- SLIDE 8 — GitOps (Layout C) -------------------------------------
    s = blank_slide(prs)
    add_headline(s, "A Peek at GitOps")
    left = card(s, Inches(1.3), Inches(2.0), Inches(4.9), Inches(3.3),
                "\U0001F4DC", "Git = source of truth for infrastructure",
                "Declarative config in repo",
                title_size=15, body_size=13)
    right = card(s, Inches(7.1), Inches(2.0), Inches(4.9), Inches(3.3),
                 "\U0001F504", "Cluster reconciles itself",
                 "Desired state vs actual state",
                 title_size=15, body_size=13)
    add_fly_in_animation(s, left, "fromBottom", 0)
    add_fly_in_animation(s, right, "fromBottom", 300)
    titles.append("8  GitOps")

    # ---- SLIDE 9 — CI/CD Section Title -----------------------------------
    section_divider(prs, "\u2699\uFE0F", "CI/CD Pipelines",
                    "GitHub Actions in practice")
    titles.append("9  Section: CI/CD Pipelines")

    # ---- SLIDE 10 — What is CI (Layout C) --------------------------------
    s = blank_slide(prs)
    add_headline(s, "Continuous Integration")
    xs, cw, top, ch = row_positions(3)
    data = [
        ("\U0001F501", "Merge often", "Small, frequent merges to main"),
        ("\U0001F3D7\uFE0F", "Build automatically", "Every push triggers a build"),
        ("\U0001F9EA", "Test automatically", "Catch bugs before humans do"),
    ]
    for i, (emo, t, b) in enumerate(data):
        c = card(s, xs[i], top, cw, ch, emo, t, b)
        add_fly_in_animation(s, c, "fromBottom", 200 * i)
    titles.append("10  Continuous Integration")

    # ---- SLIDE 11 — CD vs Deployment (Layout C) --------------------------
    s = blank_slide(prs)
    add_headline(s, "Continuous Delivery vs Deployment")
    left = card(s, Inches(1.3), Inches(2.0), Inches(4.9), Inches(3.3),
                "\U0001F4E6", "Continuous Delivery",
                "Ready to deploy at any time.\nHuman presses the button.",
                title_size=17, body_size=13)
    right = card(s, Inches(7.1), Inches(2.0), Inches(4.9), Inches(3.3),
                 "\U0001F680", "Continuous Deployment",
                 "Every passing build goes to production automatically.",
                 title_size=17, body_size=13)
    add_fly_in_animation(s, left, "fromLeft", 0)
    add_fly_in_animation(s, right, "fromRight", 200)
    titles.append("11  CD vs Deployment")

    # ---- SLIDE 12 — GitHub Actions (Layout C) ----------------------------
    s = blank_slide(prs)
    add_headline(s, "What is GitHub Actions?")
    xs, cw, top, ch = row_positions(4)
    data = [
        ("\U0001F4C4", "Workflow", "YAML file in .github/workflows/"),
        ("\U0001F3AF", "Trigger", "on: push, pull_request, schedule"),
        ("\U0001F3C3", "Job", "Runs on a runner (Ubuntu, Mac, Windows)"),
        ("\U0001F527", "Step", "Shell command or reusable Action"),
    ]
    for i, (emo, t, b) in enumerate(data):
        c = card(s, xs[i], top, cw, ch, emo, t, b)
        add_fly_in_animation(s, c, "fromBottom", 200 * i)
    titles.append("12  GitHub Actions")

    # ---- SLIDE 13 — Docker Section Title ---------------------------------
    section_divider(prs, "\U0001F433", "Docker & Containers",
                    "Ship the environment, not just the code")
    titles.append("13  Section: Docker & Containers")

    # ---- SLIDE 14 — What is a Container (Layout A) -----------------------
    s = blank_slide(prs)
    add_headline(s, "What is a Container?")
    box = add_rounded_rect(s, Inches(3.17), Inches(2.0), Inches(7.0),
                           Inches(1.9), INDIGO, radius=0.1)
    set_shape_text(box, "\U0001F4E6  Your App + Dependencies + Runtime",
                   font_size=22, bold=True, color=WHITE)
    same = add_textbox(s, "Runs the same everywhere. Always.",
                       Inches(0.7), Inches(4.1), Inches(11.93), Inches(0.7),
                       font_size=22, bold=True, color=INDIGO,
                       align=PP_ALIGN.CENTER)
    l1 = add_textbox(s, "No 'works on my machine'", Inches(1.5), Inches(5.1),
                     Inches(4.5), Inches(0.7), font_size=16, color=BODY_TXT,
                     align=PP_ALIGN.CENTER)
    l2 = add_textbox(s, "Isolated, portable, fast", Inches(7.33), Inches(5.1),
                     Inches(4.5), Inches(0.7), font_size=16, color=BODY_TXT,
                     align=PP_ALIGN.CENTER)
    add_fade_animation(s, box, 0)
    add_fade_animation(s, same, 400)
    add_fade_animation(s, l1, 800)
    add_fade_animation(s, l2, 1000)
    titles.append("14  What is a Container")

    # ---- SLIDE 15 — VMs vs Containers (Layout C) -------------------------
    s = blank_slide(prs)
    add_headline(s, "VMs vs Containers")
    left = card(s, Inches(1.3), Inches(2.0), Inches(4.9), Inches(3.3),
                "\U0001F5A5\uFE0F", "Virtual Machine",
                "Full OS per app.\nHeavy. Slow to start. GBs.",
                title_size=17, body_size=13)
    right = card(s, Inches(7.1), Inches(2.0), Inches(4.9), Inches(3.3),
                 "\U0001F4E6", "Container",
                 "Shared OS kernel.\nLightweight. Starts in seconds. MBs.",
                 title_size=17, body_size=13)
    add_fly_in_animation(s, left, "fromLeft", 0)
    add_fly_in_animation(s, right, "fromRight", 200)
    titles.append("15  VMs vs Containers")

    # ---- SLIDE 16 — Docker Architecture (Layout C) -----------------------
    s = blank_slide(prs)
    add_headline(s, "Docker Architecture")
    xs, cw, top, ch = row_positions(4)
    data = [
        ("\U0001F4C4", "Dockerfile", "Recipe \u2014 how to build the image"),
        ("\U0001F5BC\uFE0F", "Image", "Snapshot \u2014 built from Dockerfile"),
        ("\U0001F4E6", "Container", "Running instance of an image"),
        ("\U0001F3EA", "Registry", "Store & share images (Docker Hub, SAP)"),
    ]
    for i, (emo, t, b) in enumerate(data):
        c = card(s, xs[i], top, cw, ch, emo, t, b)
        add_fly_in_animation(s, c, "fromBottom", 200 * i)
    titles.append("16  Docker Architecture")

    # ---- SLIDE 17 — Cloud Section Title ----------------------------------
    section_divider(prs, "\u2601\uFE0F", "Cloud & SAP BTP",
                    "Where your apps live")
    titles.append("17  Section: Cloud & SAP BTP")

    # ---- SLIDE 18 — What is Cloud (Layout C) -----------------------------
    s = blank_slide(prs)
    add_headline(s, "What is Cloud Computing?")
    xs, cw, top, ch = row_positions(3)
    data = [
        ("\U0001F4A1", "On-demand", "Compute, storage, networking \u2014 rented not owned"),
        ("\U0001F4C8", "Elastic", "Scale up in seconds, pay for what you use"),
        ("\U0001F30D", "Global", "Run anywhere, reach everywhere"),
    ]
    for i, (emo, t, b) in enumerate(data):
        c = card(s, xs[i], top, cw, ch, emo, t, b)
        add_fly_in_animation(s, c, "fromBottom", 200 * i)
    titles.append("18  What is Cloud Computing")

    # ---- SLIDE 19 — IaaS PaaS SaaS (Layout C) ----------------------------
    s = blank_slide(prs)
    add_headline(s, "IaaS / PaaS / SaaS")
    xs, cw, top, ch = row_positions(3)
    data = [
        ("\U0001F3D7\uFE0F", "IaaS",
         "You manage: OS, runtime, app.\nProvider: hardware.\ne.g. AWS EC2"),
        ("\U0001F6E0\uFE0F", "PaaS",
         "You manage: app + data.\nProvider: everything else.\ne.g. Cloud Foundry"),
        ("\U0001F4F1", "SaaS",
         "You use it. Provider manages all.\ne.g. Gmail, SAP S/4HANA Cloud"),
    ]
    for i, (emo, t, b) in enumerate(data):
        c = card(s, xs[i], top, cw, ch, emo, t, b)
        add_fly_in_animation(s, c, "fromBottom", 200 * i)
    titles.append("19  IaaS / PaaS / SaaS")

    # ---- SLIDE 20 — SAP BTP (Layout C) -----------------------------------
    s = blank_slide(prs)
    add_headline(s, "SAP Business Technology Platform")
    xs, cw, top, ch = row_positions(4)
    data = [
        ("\U0001F527", "Build", "Cloud-native apps with SAP tools"),
        ("\U0001F517", "Integrate", "Connect SAP & third-party systems"),
        ("\U0001F4CA", "Extend", "Add capabilities to SAP products"),
        ("\U0001F916", "Intelligence", "AI/ML embedded in workflows"),
    ]
    for i, (emo, t, b) in enumerate(data):
        c = card(s, xs[i], top, cw, ch, emo, t, b)
        add_fly_in_animation(s, c, "fromBottom", 200 * i)
    titles.append("20  SAP BTP")

    # ---- SLIDE 21 — K8s Section Title ------------------------------------
    section_divider(prs, "\u2638\uFE0F", "Kubernetes",
                    "Orchestrating containers at scale")
    titles.append("21  Section: Kubernetes")

    # ---- SLIDE 22 — One Container Problem (Layout A) ---------------------
    s = blank_slide(prs)
    add_headline(s, "One Container is Easy. Hundreds Isn't.")
    boxes = add_textbox(s, "\U0001F4E6 \U0001F4E6 \U0001F4E6 \U0001F4E6 "
                           "\U0001F4E6 \U0001F4E6 \U0001F4E6 \U0001F4E6",
                        Inches(0.7), Inches(1.8), Inches(11.93), Inches(1.0),
                        font_size=40, align=PP_ALIGN.CENTER,
                        anchor=MSO_ANCHOR.MIDDLE)
    chaos = add_textbox(s, "\u2194\uFE0F   \u2194\uFE0F   \u2194\uFE0F",
                        Inches(0.7), Inches(2.9), Inches(11.93), Inches(0.7),
                        font_size=28, color=INDIGO_MID, align=PP_ALIGN.CENTER)
    probs = [
        "How do you restart a crashed container?",
        "How do you load-balance across 50 instances?",
        "How do you roll out a new version with zero downtime?",
    ]
    add_fade_animation(s, boxes, 0)
    add_fade_animation(s, chaos, 400)
    for i, p in enumerate(probs):
        lbl = add_textbox(s, p, Inches(1.5), Inches(3.8) + Inches(0.65) * i,
                          Inches(10.33), Inches(0.6), font_size=18,
                          color=BODY_TXT, align=PP_ALIGN.CENTER)
        add_fade_animation(s, lbl, 800 + 400 * i)
    titles.append("22  One Container Problem")

    # ---- SLIDE 23 — What K8s Solves (Layout C) ---------------------------
    s = blank_slide(prs)
    add_headline(s, "What Kubernetes Solves")
    xs, cw, top, ch = row_positions(4)
    data = [
        ("\U0001F504", "Self-healing", "Crashed container? K8s restarts it automatically"),
        ("\u2696\uFE0F", "Load balancing", "Traffic spread across healthy pods"),
        ("\U0001F4E6", "Rolling updates", "Deploy new version, zero downtime"),
        ("\U0001F4C8", "Autoscaling", "More traffic? Spin up more pods"),
    ]
    for i, (emo, t, b) in enumerate(data):
        c = card(s, xs[i], top, cw, ch, emo, t, b)
        add_fly_in_animation(s, c, "fromBottom", 200 * i)
    titles.append("23  What K8s Solves")

    # ---- SLIDE 24 — Scaling (Layout C) -----------------------------------
    s = blank_slide(prs)
    add_headline(s, "Scaling in Kubernetes")
    left = card(s, Inches(1.3), Inches(1.8), Inches(4.9), Inches(2.5),
                "\u2195\uFE0F", "Vertical Scaling",
                "Make the box bigger. Has limits.",
                title_size=17, body_size=13)
    right = card(s, Inches(7.1), Inches(1.8), Inches(4.9), Inches(2.5),
                 "\u2194\uFE0F", "Horizontal Scaling",
                 "Add more boxes. K8s default. No ceiling.",
                 title_size=17, body_size=13)
    wide = add_rounded_rect(s, Inches(1.3), Inches(4.5), Inches(10.7),
                            Inches(1.3), INDIGO_PALE,
                            line_color=INDIGO_MUTED, line_width=1.0)
    set_shape_text(wide, "HPA: Horizontal Pod Autoscaler \u2014 watches "
                         "CPU/memory, adds pods automatically",
                   font_size=15, bold=True, color=HEADING_TXT)
    add_fly_in_animation(s, left, "fromLeft", 0)
    add_fly_in_animation(s, right, "fromRight", 200)
    add_fly_in_animation(s, wide, "fromBottom", 500)
    titles.append("24  Scaling")

    # ---- SLIDE 25 — Monitoring Section Title -----------------------------
    section_divider(prs, "\U0001F4E1", "Monitoring & Observability",
                    "You can't fix what you can't see")
    titles.append("25  Section: Monitoring & Observability")

    # ---- SLIDE 26 — Why Monitoring Matters (Layout A) --------------------
    s = blank_slide(prs)
    add_headline(s, "Why Monitoring Matters")
    fire = add_emoji(s, "\U0001F525", Inches(0), Inches(1.5), SLIDE_W,
                     Inches(1.6), size=80)
    line = add_textbox(s, "Production is on fire. Do you know?",
                       Inches(0.7), Inches(3.2), Inches(11.93), Inches(0.7),
                       font_size=24, bold=True, color=INDIGO,
                       align=PP_ALIGN.CENTER)
    add_fade_animation(s, fire, 0)
    add_fade_animation(s, line, 400)
    labels = ["Mean Time to Detect (MTTD)", "Mean Time to Recover (MTTR)",
              "Customer trust"]
    lw = Inches(3.7)
    gap = Inches(0.35)
    total = lw * 3 + gap * 2
    startx = (SLIDE_W - total) / 2
    for i, txt in enumerate(labels):
        r = add_rounded_rect(s, startx + i * (lw + gap), Inches(4.4), lw,
                             Inches(1.0), INDIGO_PALE,
                             line_color=INDIGO_MUTED, line_width=1.0)
        set_shape_text(r, txt, font_size=15, bold=True, color=HEADING_TXT)
        add_fade_animation(s, r, 800 + 300 * i)
    titles.append("26  Why Monitoring Matters")

    # ---- SLIDE 27 — Three Pillars (Layout C) -----------------------------
    s = blank_slide(prs)
    add_headline(s, "The Three Pillars of Observability")
    xs, cw, top, ch = row_positions(3)
    data = [
        ("\U0001F4CA", "Metrics", "Numbers over time.\nCPU, latency, error rate."),
        ("\U0001F4CB", "Logs", "Text records of events.\nWhat happened and when."),
        ("\U0001F50D", "Traces", "Request journey across services.\nWhere it slowed down."),
    ]
    for i, (emo, t, b) in enumerate(data):
        c = card(s, xs[i], top, cw, ch, emo, t, b, body_size=13)
        add_fly_in_animation(s, c, "fromBottom", 200 * i)
    titles.append("27  Three Pillars")

    # ---- SLIDE 28 — Closing the Loop (Layout A) --------------------------
    s = blank_slide(prs)
    hero = add_emoji(s, "\u221E", Inches(0), Inches(0.5), SLIDE_W, Inches(2.0),
                     size=120, color=INDIGO)
    title = add_textbox(s, "The Loop is Complete", Inches(0.5), Inches(2.5),
                        Inches(12.33), Inches(0.9), font_size=36, bold=True,
                        color=HEADING_TXT, align=PP_ALIGN.CENTER,
                        anchor=MSO_ANCHOR.MIDDLE)
    add_fade_animation(s, hero, 0)
    add_fly_in_animation(s, title, "fromBottom", 400)
    stages = ["Code", "Git", "CI/CD", "Docker", "Cloud", "K8s", "Monitor"]
    pill_w, pill_h = Inches(1.5), Inches(0.75)
    gap = Inches(0.2)
    total = pill_w * 7 + gap * 6
    startx = (SLIDE_W - total) / 2
    y = Inches(3.9)
    for i, txt in enumerate(stages):
        px = startx + i * (pill_w + gap)
        p = pill(s, px, y, pill_w, pill_h, txt, size=13)
        add_fade_animation(s, p, 800 + 250 * i)
    foot = add_textbox(s, "Every tool you learned today is one stage in this loop.",
                       Inches(0.7), Inches(5.3), Inches(11.93), Inches(0.7),
                       font_size=18, italic=True, color=INDIGO_MID,
                       align=PP_ALIGN.CENTER)
    add_fade_animation(s, foot, 800 + 250 * 7)
    titles.append("28  Closing the Loop")

    return titles


def slide_oval(slide, x, y, w, h, line_color):
    """Transparent-fill oval with a coloured border (for infinity ovals)."""
    o = slide.shapes.add_shape(MSO_SHAPE.OVAL, x, y, w, h)
    o.fill.background()
    o.line.color.rgb = line_color
    o.line.width = Pt(3.0)
    o.shadow.inherit = False
    return o


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main():
    os.makedirs(PPTX_DIR, exist_ok=True)
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H

    titles = build(prs)
    _flush_animations()

    for t in titles:
        print("  +  Slide", t)

    prs.save(OUT_PATH)
    count = len(prs.slides._sldIdLst)
    print("\nSaved:", OUT_PATH, "(", count, "slides )")


if __name__ == "__main__":
    main()
