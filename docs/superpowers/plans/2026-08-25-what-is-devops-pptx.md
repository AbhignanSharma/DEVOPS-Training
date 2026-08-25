# What is DevOps — PPTX Builder Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build `build_01_what_is_devops.py` — a python-pptx script that generates a polished 7-slide "What is DevOps?" deck with indigo light theme, mixed layouts, hybrid animations, and writes it to `slides/pptx/01-what-is-devops.pptx`.

**Architecture:** One standalone Python script (`build_01_what_is_devops.py`) at the repo root. It defines helper functions for shared styling (colours, fonts, rounded rectangles, emoji+label cards, animation XML) and one function per slide. A `main()` function calls all slide builders in order and saves the file.

**Tech Stack:** Python 3, python-pptx, lxml (for animation XML injection)

---

## File Map

| File | Action | Responsibility |
|------|--------|----------------|
| `build_01_what_is_devops.py` | Create | Full builder script — helpers + 7 slide functions + main |
| `slides/pptx/01-what-is-devops.pptx` | Overwrite | Output deck |

---

## Colour & Font Constants (used across all tasks)

```python
# Colours (RGB)
INDIGO      = RGBColor(0x4F, 0x46, 0xE5)   # primary accent
INDIGO_MID  = RGBColor(0x81, 0x8C, 0xF8)   # secondary / arrows
INDIGO_PALE = RGBColor(0xED, 0xE9, 0xFE)   # card fill
INDIGO_MUTED= RGBColor(0xC4, 0xB5, 0xFD)   # muted pills
WHITE       = RGBColor(0xFF, 0xFF, 0xFF)
HEADING_TXT = RGBColor(0x1E, 0x1B, 0x4B)   # dark indigo text
BODY_TXT    = RGBColor(0x4B, 0x55, 0x63)   # grey body text
GREY_TXT    = RGBColor(0x9C, 0xA3, 0xAF)   # muted comparison col
SLIDE_BG    = RGBColor(0xFF, 0xFF, 0xFF)    # white background

# Slide dimensions (16:9 widescreen)
SLIDE_W = Inches(13.33)
SLIDE_H = Inches(7.5)
```

---

## Task 1: Scaffold the script and shared helpers

**Files:**
- Create: `build_01_what_is_devops.py`

- [ ] **Step 1: Create the file with imports, constants, and helper functions**

Create `build_01_what_is_devops.py` at the repo root with:

```python
#!/usr/bin/env python3
"""
Builds slides/pptx/01-what-is-devops.pptx
7-slide "What is DevOps?" deck — indigo light theme, hybrid animations.
"""
import os
from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt, Emu

# ── Colours ────────────────────────────────────────────────────────────────
INDIGO       = RGBColor(0x4F, 0x46, 0xE5)
INDIGO_MID   = RGBColor(0x81, 0x8C, 0xF8)
INDIGO_PALE  = RGBColor(0xED, 0xE9, 0xFE)
INDIGO_MUTED = RGBColor(0xC4, 0xB5, 0xFD)
WHITE        = RGBColor(0xFF, 0xFF, 0xFF)
HEADING_TXT  = RGBColor(0x1E, 0x1B, 0x4B)
BODY_TXT     = RGBColor(0x4B, 0x55, 0x63)
GREY_TXT     = RGBColor(0x9C, 0xA3, 0xAF)

# ── Slide dimensions (16:9) ────────────────────────────────────────────────
SLIDE_W = Inches(13.33)
SLIDE_H = Inches(7.5)

OUT_PATH = os.path.join(os.path.dirname(__file__),
                        "slides", "pptx", "01-what-is-devops.pptx")


# ── Helpers ────────────────────────────────────────────────────────────────

def blank_slide(prs):
    """Add a blank slide (layout 6) and set white background."""
    blank_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(blank_layout)
    bg = slide.background.fill
    bg.solid()
    bg.fore_color.rgb = WHITE
    return slide


def add_textbox(slide, text, x, y, w, h, *,
                font_size=24, bold=False, color=HEADING_TXT,
                align=PP_ALIGN.LEFT, italic=False):
    """Add a single-paragraph textbox and return the shape."""
    txb = slide.shapes.add_textbox(x, y, w, h)
    tf = txb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    return txb


def add_rounded_rect(slide, x, y, w, h, fill_color, *,
                     line_color=None, line_width=Pt(1.5), radius=Emu(120000)):
    """Add a rounded rectangle shape."""
    shape = slide.shapes.add_shape(
        1,  # MSO_SHAPE_TYPE.ROUNDED_RECTANGLE = 1 (freeform workaround below)
        x, y, w, h
    )
    # Use RoundRect autoshape type 5
    shape.shape_type  # access to trigger lazy init
    sp = shape._element
    spPr = sp.find(qn('p:spPr'))
    # set autoshape to roundRect
    prstGeom = spPr.find(qn('a:prstGeom'))
    if prstGeom is not None:
        prstGeom.set('prst', 'roundRect')
        avLst = prstGeom.find(qn('a:avLst'))
        if avLst is None:
            avLst = etree.SubElement(prstGeom, qn('a:avLst'))
        else:
            avLst.clear()
        gd = etree.SubElement(avLst, qn('a:gd'))
        gd.set('name', 'adj')
        gd.set('fmla', 'val 30000')  # ~30% corner rounding
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if line_color:
        shape.line.color.rgb = line_color
        shape.line.width = line_width
    else:
        shape.line.fill.background()
    return shape


def set_shape_text(shape, text, font_size=18, bold=False,
                   color=HEADING_TXT, align=PP_ALIGN.CENTER):
    """Set text on a shape's text frame."""
    tf = shape.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    p.clear()
    run = p.add_run()
    run.text = text
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.color.rgb = color


def add_fade_animation(slide, shape, delay_ms=0):
    """Inject a fade-in entrance animation on a shape."""
    spTree = slide.shapes._spTree
    timing = slide._element.find(qn('p:timing'))
    if timing is None:
        timing = etree.SubElement(slide._element, qn('p:timing'))

    tnLst = timing.find(qn('p:tnLst'))
    if tnLst is None:
        tnLst = etree.SubElement(timing, qn('p:tnLst'))

    # Build minimal click-triggered fade sequence
    par_tm = etree.fromstring(f'''
    <p:par xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"
           xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">
      <p:cTn id="1" dur="indefinite" restart="whenNotActive" nodeType="clickEffect">
        <p:childTnLst>
          <p:par>
            <p:cTn id="2" fill="hold">
              <p:stCondLst><p:cond delay="{delay_ms}"/></p:stCondLst>
              <p:childTnLst>
                <p:animEffect transition="in" filter="fade">
                  <p:cBhvr>
                    <p:cTn id="3" dur="500" fill="hold"/>
                    <p:tgtEl>
                      <p:spTgt spid="{shape.shape_id}"/>
                    </p:tgtEl>
                  </p:cBhvr>
                </p:animEffect>
              </p:childTnLst>
            </p:cTn>
          </p:par>
        </p:childTnLst>
      </p:cTn>
    </p:par>''')

    tnLst.append(par_tm)


def add_fly_in_animation(slide, shape, direction="fromBottom", delay_ms=0):
    """Inject a fly-in entrance animation on a shape."""
    timing = slide._element.find(qn('p:timing'))
    if timing is None:
        timing = etree.SubElement(slide._element, qn('p:timing'))
    tnLst = timing.find(qn('p:tnLst'))
    if tnLst is None:
        tnLst = etree.SubElement(timing, qn('p:tnLst'))

    par_tm = etree.fromstring(f'''
    <p:par xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
      <p:cTn id="1" dur="indefinite" restart="whenNotActive" nodeType="clickEffect">
        <p:childTnLst>
          <p:par>
            <p:cTn id="2" fill="hold">
              <p:stCondLst><p:cond delay="{delay_ms}"/></p:stCondLst>
              <p:childTnLst>
                <p:animEffect transition="in" filter="fly" subtype="{direction}">
                  <p:cBhvr>
                    <p:cTn id="3" dur="500" fill="hold"/>
                    <p:tgtEl>
                      <p:spTgt spid="{shape.shape_id}"/>
                    </p:tgtEl>
                  </p:cBhvr>
                </p:animEffect>
              </p:childTnLst>
            </p:cTn>
          </p:par>
        </p:childTnLst>
      </p:cTn>
    </p:par>''')
    tnLst.append(par_tm)


def main():
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H

    build_slide1(prs)
    build_slide2(prs)
    build_slide3(prs)
    build_slide4(prs)
    build_slide5(prs)
    build_slide6(prs)
    build_slide7(prs)

    prs.save(OUT_PATH)
    print(f"Saved: {OUT_PATH}  ({len(prs.slides)} slides)")


if __name__ == "__main__":
    main()
```

- [ ] **Step 2: Verify the script scaffolds without error (no slides yet)**

Add stub functions before `main()` so it runs:

```python
def build_slide1(prs): pass
def build_slide2(prs): pass
def build_slide3(prs): pass
def build_slide4(prs): pass
def build_slide5(prs): pass
def build_slide6(prs): pass
def build_slide7(prs): pass
```

Run:
```bash
cd /Users/I578376/Documents/Devops_Training/Internal-Repo
python3 build_01_what_is_devops.py
```
Expected output:
```
Saved: slides/pptx/01-what-is-devops.pptx  (0 slides)
```

- [ ] **Step 3: Commit**

```bash
git add build_01_what_is_devops.py
git commit -m "feat: scaffold DevOps PPTX builder with helpers and stubs"
```

---

## Task 2: Slide 1 — Title (Visual-First)

**Files:**
- Modify: `build_01_what_is_devops.py` — replace `build_slide1` stub

**Layout:** White bg, large `∞` hero centred, title below, subtitle + tagline fade in.

- [ ] **Step 1: Replace `build_slide1` stub with implementation**

```python
def build_slide1(prs):
    """Slide 1 — Title: hero ∞ + title + subtitle + tagline."""
    slide = blank_slide(prs)

    # Subtle indigo radial gradient background overlay (light rectangle)
    bg_rect = slide.shapes.add_shape(1, Inches(0), Inches(0), SLIDE_W, SLIDE_H)
    bg_rect.fill.solid()
    bg_rect.fill.fore_color.rgb = RGBColor(0xF5, 0xF4, 0xFF)
    bg_rect.line.fill.background()

    # Hero ∞ symbol
    hero = add_textbox(
        slide, "∞",
        Inches(4.5), Inches(0.6), Inches(4.3), Inches(2.8),
        font_size=160, bold=True, color=INDIGO, align=PP_ALIGN.CENTER
    )

    # Title
    title = add_textbox(
        slide, "What is DevOps?",
        Inches(1.5), Inches(3.3), Inches(10.3), Inches(1.1),
        font_size=48, bold=True, color=HEADING_TXT, align=PP_ALIGN.CENTER
    )

    # Subtitle
    subtitle = add_textbox(
        slide, "SAP Scholar Program  ·  DevOps Track",
        Inches(1.5), Inches(4.35), Inches(10.3), Inches(0.6),
        font_size=22, color=INDIGO_MID, align=PP_ALIGN.CENTER
    )

    # Tagline
    tagline = add_textbox(
        slide, "Culture first, tools second.",
        Inches(1.5), Inches(5.0), Inches(10.3), Inches(0.55),
        font_size=18, italic=True, color=BODY_TXT, align=PP_ALIGN.CENTER
    )

    # Animations: hero fades first (on show), rest on click
    add_fade_animation(slide, hero, delay_ms=0)
    add_fade_animation(slide, title, delay_ms=0)
    add_fade_animation(slide, subtitle, delay_ms=0)
    add_fade_animation(slide, tagline, delay_ms=0)
```

- [ ] **Step 2: Run and verify slide 1 is generated**

```bash
python3 build_01_what_is_devops.py
```
Expected:
```
Saved: slides/pptx/01-what-is-devops.pptx  (1 slides)
```
Open `slides/pptx/01-what-is-devops.pptx` in PowerPoint / LibreOffice and confirm:
- Slide 1 shows `∞` large centred, title, subtitle, tagline on pale indigo background.

- [ ] **Step 3: Commit**

```bash
git add build_01_what_is_devops.py slides/pptx/01-what-is-devops.pptx
git commit -m "feat: add slide 1 - title hero with infinity symbol"
```

---

## Task 3: Slide 2 — Dev vs Ops Silos (Card Grid)

**Files:**
- Modify: `build_01_what_is_devops.py` — replace `build_slide2` stub

**Layout:** Headline top, two cards side-by-side (Dev left, Ops right), conflict icon centre, quote bottom.

- [ ] **Step 1: Replace `build_slide2` stub**

```python
def build_slide2(prs):
    """Slide 2 — The Problem: Dev vs Ops Silos."""
    slide = blank_slide(prs)

    # Headline
    headline = add_textbox(
        slide, "The Problem: Dev vs Ops Silos",
        Inches(0.6), Inches(0.35), Inches(12.1), Inches(0.7),
        font_size=32, bold=True, color=HEADING_TXT
    )

    # Dev card (left)
    dev_card = add_rounded_rect(
        slide, Inches(0.6), Inches(1.25), Inches(4.8), Inches(4.2),
        INDIGO_PALE, line_color=INDIGO_MID
    )

    dev_emoji = add_textbox(
        slide, "💻",
        Inches(0.6), Inches(1.5), Inches(4.8), Inches(1.1),
        font_size=52, align=PP_ALIGN.CENTER
    )
    add_textbox(
        slide, "DEV",
        Inches(0.6), Inches(2.55), Inches(4.8), Inches(0.55),
        font_size=22, bold=True, color=INDIGO, align=PP_ALIGN.CENTER
    )
    add_textbox(
        slide, "Wants to ship new features fast.\nChange is progress.",
        Inches(0.85), Inches(3.1), Inches(4.3), Inches(1.0),
        font_size=16, color=BODY_TXT, align=PP_ALIGN.CENTER
    )
    add_textbox(
        slide, "→ Move fast",
        Inches(0.85), Inches(4.1), Inches(4.3), Inches(0.7),
        font_size=15, italic=True, color=INDIGO_MID, align=PP_ALIGN.CENTER
    )

    # Conflict icon (centre)
    conflict = add_textbox(
        slide, "⚔️",
        Inches(5.6), Inches(2.4), Inches(2.1), Inches(1.0),
        font_size=44, align=PP_ALIGN.CENTER
    )

    # Ops card (right)
    ops_card = add_rounded_rect(
        slide, Inches(7.93), Inches(1.25), Inches(4.8), Inches(4.2),
        INDIGO_PALE, line_color=INDIGO_MID
    )

    add_textbox(
        slide, "🖥️",
        Inches(7.93), Inches(1.5), Inches(4.8), Inches(1.1),
        font_size=52, align=PP_ALIGN.CENTER
    )
    add_textbox(
        slide, "OPS",
        Inches(7.93), Inches(2.55), Inches(4.8), Inches(0.55),
        font_size=22, bold=True, color=INDIGO, align=PP_ALIGN.CENTER
    )
    add_textbox(
        slide, "Wants the system stable.\nNo change = no risk.",
        Inches(8.18), Inches(3.1), Inches(4.3), Inches(1.0),
        font_size=16, color=BODY_TXT, align=PP_ALIGN.CENTER
    )
    add_textbox(
        slide, "→ Keep stable",
        Inches(8.18), Inches(4.1), Inches(4.3), Inches(0.7),
        font_size=15, italic=True, color=INDIGO_MID, align=PP_ALIGN.CENTER
    )

    # Quote bottom
    quote = add_textbox(
        slide, "\"It worked on my machine.\"",
        Inches(1.5), Inches(5.7), Inches(10.3), Inches(0.6),
        font_size=20, italic=True, color=INDIGO, align=PP_ALIGN.CENTER
    )

    # Animations
    add_fly_in_animation(slide, dev_card, direction="fromLeft")
    add_fly_in_animation(slide, dev_emoji, direction="fromLeft")
    add_fly_in_animation(slide, conflict, direction="fromBottom")
    add_fly_in_animation(slide, ops_card, direction="fromRight")
    add_fade_animation(slide, quote)
```

- [ ] **Step 2: Run and verify**

```bash
python3 build_01_what_is_devops.py
```
Expected:
```
Saved: slides/pptx/01-what-is-devops.pptx  (2 slides)
```
Open the file and confirm slide 2 shows two cards with Dev/Ops, a conflict icon, and the quote.

- [ ] **Step 3: Commit**

```bash
git add build_01_what_is_devops.py slides/pptx/01-what-is-devops.pptx
git commit -m "feat: add slide 2 - dev vs ops silos card layout"
```

---

## Task 4: Slide 3 — Traditional vs DevOps (Split Comparison)

**Files:**
- Modify: `build_01_what_is_devops.py` — replace `build_slide3` stub

**Layout:** Headline, two columns (Traditional grey | DevOps indigo), 4 rows revealed one by one.

- [ ] **Step 1: Replace `build_slide3` stub**

```python
def build_slide3(prs):
    """Slide 3 — Traditional SDLC vs DevOps split comparison."""
    slide = blank_slide(prs)

    # Headline
    headline = add_textbox(
        slide, "Traditional SDLC  vs  DevOps",
        Inches(0.6), Inches(0.35), Inches(12.1), Inches(0.7),
        font_size=32, bold=True, color=HEADING_TXT
    )

    # Column headers
    trad_hdr = add_rounded_rect(
        slide, Inches(0.6), Inches(1.2), Inches(5.7), Inches(0.55),
        INDIGO_MID
    )
    set_shape_text(trad_hdr, "Traditional", font_size=16, bold=True, color=WHITE)

    devops_hdr = add_rounded_rect(
        slide, Inches(7.03), Inches(1.2), Inches(5.7), Inches(0.55),
        INDIGO
    )
    set_shape_text(devops_hdr, "DevOps  ✓", font_size=16, bold=True, color=WHITE)

    rows = [
        ("Throws code over the wall to Ops",   "Dev + Ops share ownership"),
        ("Big, rare, risky releases",           "Small, frequent, safe releases"),
        ("Manual steps, human error",           "Automated, repeatable"),
        ("Blame when it breaks",                "Shared responsibility, fast fix"),
    ]

    row_y = Inches(1.9)
    row_h = Inches(1.05)
    row_gap = Inches(0.08)

    trad_shapes = []
    devops_shapes = []

    for trad_text, devops_text in rows:
        t_box = add_rounded_rect(
            slide, Inches(0.6), row_y, Inches(5.7), row_h,
            RGBColor(0xF3, 0xF4, 0xF6), line_color=RGBColor(0xE5, 0xE7, 0xEB)
        )
        set_shape_text(t_box, trad_text, font_size=15, color=GREY_TXT, align=PP_ALIGN.LEFT)
        # Left-align text via xml tweak
        tf = t_box.text_frame
        tf.paragraphs[0].alignment = PP_ALIGN.LEFT
        for run in tf.paragraphs[0].runs:
            run.font.color.rgb = GREY_TXT

        d_box = add_rounded_rect(
            slide, Inches(7.03), row_y, Inches(5.7), row_h,
            INDIGO_PALE, line_color=INDIGO_MID
        )
        set_shape_text(d_box, devops_text, font_size=15, color=INDIGO, align=PP_ALIGN.LEFT)
        tf2 = d_box.text_frame
        tf2.paragraphs[0].alignment = PP_ALIGN.LEFT
        for run in tf2.paragraphs[0].runs:
            run.font.color.rgb = INDIGO

        trad_shapes.append(t_box)
        devops_shapes.append(d_box)
        row_y += row_h + row_gap

    # Animate: header row fades in, then each pair reveals on click
    add_fade_animation(slide, trad_hdr)
    add_fade_animation(slide, devops_hdr)
    for t, d in zip(trad_shapes, devops_shapes):
        add_fly_in_animation(slide, t, direction="fromLeft")
        add_fly_in_animation(slide, d, direction="fromRight")
```

- [ ] **Step 2: Run and verify**

```bash
python3 build_01_what_is_devops.py
```
Expected:
```
Saved: slides/pptx/01-what-is-devops.pptx  (3 slides)
```
Confirm slide 3 shows two columns with 4 row pairs.

- [ ] **Step 3: Commit**

```bash
git add build_01_what_is_devops.py slides/pptx/01-what-is-devops.pptx
git commit -m "feat: add slide 3 - traditional vs devops split comparison"
```

---

## Task 5: Slide 4 — DevOps Culture Pillars (4 Cards)

**Files:**
- Modify: `build_01_what_is_devops.py` — replace `build_slide4` stub

**Layout:** Headline top, 4 icon cards in a row, each zooms in one by one.

- [ ] **Step 1: Replace `build_slide4` stub**

```python
def build_slide4(prs):
    """Slide 4 — DevOps is Culture First: 4 pillar cards."""
    slide = blank_slide(prs)

    # Headline
    add_textbox(
        slide, "DevOps is Culture First",
        Inches(0.6), Inches(0.35), Inches(12.1), Inches(0.7),
        font_size=32, bold=True, color=HEADING_TXT
    )

    pillars = [
        ("🤝", "Collaboration",          "Dev and Ops share\ngoals and tools"),
        ("🤖", "Automation",             "If you do it twice,\nscript it"),
        ("⚡", "Fast Feedback",          "Find problems in\nminutes, not weeks"),
        ("📈", "Continuous\nImprovement","Every cycle gets\na little better"),
    ]

    card_w = Inches(2.8)
    card_h = Inches(4.5)
    card_y = Inches(1.35)
    gap    = Inches(0.5)
    start_x = Inches(0.7)

    for i, (emoji, label, desc) in enumerate(pillars):
        cx = start_x + i * (card_w + gap)

        card = add_rounded_rect(
            slide, cx, card_y, card_w, card_h,
            INDIGO_PALE, line_color=INDIGO
        )

        # Emoji
        add_textbox(
            slide, emoji,
            cx, card_y + Inches(0.25), card_w, Inches(1.1),
            font_size=44, align=PP_ALIGN.CENTER
        )
        # Label
        add_textbox(
            slide, label,
            cx, card_y + Inches(1.35), card_w, Inches(0.75),
            font_size=17, bold=True, color=INDIGO, align=PP_ALIGN.CENTER
        )
        # Description
        add_textbox(
            slide, desc,
            cx + Inches(0.1), card_y + Inches(2.15), card_w - Inches(0.2), Inches(1.5),
            font_size=14, color=BODY_TXT, align=PP_ALIGN.CENTER
        )

        add_fly_in_animation(slide, card, direction="fromBottom")
```

- [ ] **Step 2: Run and verify**

```bash
python3 build_01_what_is_devops.py
```
Expected:
```
Saved: slides/pptx/01-what-is-devops.pptx  (4 slides)
```
Confirm slide 4 shows 4 cards in a row with emoji, label, description.

- [ ] **Step 3: Commit**

```bash
git add build_01_what_is_devops.py slides/pptx/01-what-is-devops.pptx
git commit -m "feat: add slide 4 - culture pillars 4-card layout"
```

---

## Task 6: Slide 5 — DevOps Infinity Loop (Visual-First)

**Files:**
- Modify: `build_01_what_is_devops.py` — replace `build_slide5` stub

**Layout:** Headline, two overlapping ovals forming an ∞ with stage labels popping in, DEV/OPS labels, footer.

- [ ] **Step 1: Replace `build_slide5` stub**

```python
def build_slide5(prs):
    """Slide 5 — The DevOps Lifecycle: Infinity Loop."""
    slide = blank_slide(prs)

    # Headline
    add_textbox(
        slide, "The DevOps Lifecycle",
        Inches(0.6), Inches(0.35), Inches(12.1), Inches(0.7),
        font_size=32, bold=True, color=HEADING_TXT
    )

    # Subheadline
    add_textbox(
        slide, "THE INFINITY LOOP",
        Inches(0.6), Inches(1.05), Inches(12.1), Inches(0.45),
        font_size=13, bold=True, color=INDIGO, align=PP_ALIGN.CENTER
    )

    # Left oval (DEV — indigo)
    left_oval = slide.shapes.add_shape(
        9,  # oval
        Inches(1.3), Inches(1.8), Inches(4.8), Inches(3.5)
    )
    left_oval.fill.background()
    left_oval.line.color.rgb = INDIGO
    left_oval.line.width = Pt(3.5)

    # Right oval (OPS — indigo mid)
    right_oval = slide.shapes.add_shape(
        9,  # oval
        Inches(7.23), Inches(1.8), Inches(4.8), Inches(3.5)
    )
    right_oval.fill.background()
    right_oval.line.color.rgb = INDIGO_MID
    right_oval.line.width = Pt(3.5)

    # DEV label
    add_textbox(
        slide, "DEV",
        Inches(1.5), Inches(5.45), Inches(1.5), Inches(0.45),
        font_size=15, bold=True, color=INDIGO
    )

    # OPS label
    add_textbox(
        slide, "OPS",
        Inches(10.33), Inches(5.45), Inches(1.5), Inches(0.45),
        font_size=15, bold=True, color=INDIGO_MID, align=PP_ALIGN.RIGHT
    )

    # Stage labels — left loop (DEV)
    dev_stages = [
        ("Plan",  Inches(2.05),  Inches(1.75)),
        ("Code",  Inches(1.05),  Inches(3.05)),
        ("Build", Inches(2.05),  Inches(4.35)),
        ("Test",  Inches(4.15),  Inches(4.35)),
    ]
    # Stage labels — right loop (OPS)
    ops_stages = [
        ("Deploy",   Inches(7.55),  Inches(4.35)),
        ("Release",  Inches(9.85),  Inches(4.35)),
        ("Operate",  Inches(10.85), Inches(3.05)),
        ("Monitor",  Inches(9.85),  Inches(1.75)),
    ]

    stage_shapes = []
    for label, lx, ly in dev_stages + ops_stages:
        color = INDIGO if (label, lx, ly) in [(l, x, y) for l, x, y in dev_stages] else INDIGO_MID
        # simpler: first 4 = dev, last 4 = ops
        s = add_textbox(
            slide, label, lx, ly, Inches(1.4), Inches(0.45),
            font_size=15, bold=True,
            color=INDIGO if label in ["Plan", "Code", "Build", "Test"] else INDIGO_MID,
            align=PP_ALIGN.CENTER
        )
        stage_shapes.append(s)

    # Footer
    footer = add_textbox(
        slide, "It's a loop, not a line — it never stops. Monitoring feeds back into planning.",
        Inches(0.6), Inches(6.35), Inches(12.1), Inches(0.7),
        font_size=15, italic=True, color=BODY_TXT, align=PP_ALIGN.CENTER
    )

    # Animations: ovals fade in, then each stage label pops in
    add_fade_animation(slide, left_oval)
    add_fade_animation(slide, right_oval)
    for s in stage_shapes:
        add_fade_animation(slide, s)
    add_fade_animation(slide, footer)
```

- [ ] **Step 2: Run and verify**

```bash
python3 build_01_what_is_devops.py
```
Expected:
```
Saved: slides/pptx/01-what-is-devops.pptx  (5 slides)
```
Confirm slide 5 shows two ovals forming an ∞ shape with stage labels.

- [ ] **Step 3: Commit**

```bash
git add build_01_what_is_devops.py slides/pptx/01-what-is-devops.pptx
git commit -m "feat: add slide 5 - devops infinity loop visual"
```

---

## Task 7: Slide 6 — DevOps at SAP (4 Tool Cards)

**Files:**
- Modify: `build_01_what_is_devops.py` — replace `build_slide6` stub

**Layout:** Same 4-card grid as Slide 4, SAP-specific tools.

- [ ] **Step 1: Replace `build_slide6` stub**

```python
def build_slide6(prs):
    """Slide 6 — How DevOps Shows Up at SAP."""
    slide = blank_slide(prs)

    add_textbox(
        slide, "How DevOps Shows Up at SAP",
        Inches(0.6), Inches(0.35), Inches(12.1), Inches(0.7),
        font_size=32, bold=True, color=HEADING_TXT
    )

    tools = [
        ("☁️",  "SAP BTP",              "Where cloud apps run.\nBusiness Technology\nPlatform."),
        ("🔧", "SAP CI/CD Service",     "Managed pipelines.\nAutomated builds &\ndeployments."),
        ("📦", "Cloud-Native / K8s",    "Containers at scale.\nKubernetes-orchestrated\nworkloads."),
        ("🔩", "SAP Piper",             "Reusable pipeline\nbuilding blocks.\n(More later today.)"),
    ]

    card_w = Inches(2.8)
    card_h = Inches(4.5)
    card_y = Inches(1.35)
    gap    = Inches(0.5)
    start_x = Inches(0.7)

    for i, (emoji, label, desc) in enumerate(tools):
        cx = start_x + i * (card_w + gap)

        card = add_rounded_rect(
            slide, cx, card_y, card_w, card_h,
            INDIGO_PALE, line_color=INDIGO
        )
        add_textbox(
            slide, emoji,
            cx, card_y + Inches(0.25), card_w, Inches(1.1),
            font_size=44, align=PP_ALIGN.CENTER
        )
        add_textbox(
            slide, label,
            cx, card_y + Inches(1.35), card_w, Inches(0.75),
            font_size=16, bold=True, color=INDIGO, align=PP_ALIGN.CENTER
        )
        add_textbox(
            slide, desc,
            cx + Inches(0.1), card_y + Inches(2.15), card_w - Inches(0.2), Inches(1.8),
            font_size=13, color=BODY_TXT, align=PP_ALIGN.CENTER
        )
        add_fly_in_animation(slide, card, direction="fromBottom")
```

- [ ] **Step 2: Run and verify**

```bash
python3 build_01_what_is_devops.py
```
Expected:
```
Saved: slides/pptx/01-what-is-devops.pptx  (6 slides)
```

- [ ] **Step 3: Commit**

```bash
git add build_01_what_is_devops.py slides/pptx/01-what-is-devops.pptx
git commit -m "feat: add slide 6 - devops at SAP tool cards"
```

---

## Task 8: Slide 7 — Today's Journey (Pipeline Pills)

**Files:**
- Modify: `build_01_what_is_devops.py` — replace `build_slide7` stub

**Layout:** Headline, pipeline of rounded pills with arrows appearing one by one, footer quote.

- [ ] **Step 1: Replace `build_slide7` stub**

```python
def build_slide7(prs):
    """Slide 7 — Today's Journey: pipeline pills."""
    slide = blank_slide(prs)

    add_textbox(
        slide, "Today's Journey",
        Inches(0.6), Inches(0.35), Inches(12.1), Inches(0.7),
        font_size=32, bold=True, color=HEADING_TXT
    )

    steps = ["Code", "Git", "CI/CD", "Docker", "Cloud/BTP", "Kubernetes", "Monitoring"]
    n = len(steps)

    pill_w  = Inches(1.55)
    pill_h  = Inches(0.75)
    arrow_w = Inches(0.38)
    total_w = n * pill_w + (n - 1) * arrow_w
    start_x = (SLIDE_W - total_w) / 2
    pill_y  = Inches(3.0)

    pill_shapes = []
    arrow_shapes = []

    for i, step in enumerate(steps):
        cx = start_x + i * (pill_w + arrow_w)

        pill = add_rounded_rect(
            slide, cx, pill_y, pill_w, pill_h,
            INDIGO, line_color=None
        )
        set_shape_text(pill, step, font_size=14, bold=True, color=WHITE)
        pill_shapes.append(pill)

        if i < n - 1:
            arrow = add_textbox(
                slide, "→",
                cx + pill_w, pill_y, arrow_w, pill_h,
                font_size=18, bold=True, color=INDIGO_MID, align=PP_ALIGN.CENTER
            )
            arrow_shapes.append(arrow)

    # Footer quote
    footer = add_textbox(
        slide, "\"Every session today is one arrow in it. Let's go.\"",
        Inches(1.0), Inches(5.8), Inches(11.33), Inches(0.65),
        font_size=18, italic=True, color=INDIGO, align=PP_ALIGN.CENTER
    )

    # Animations: pills + arrows appear in sequence
    for i, pill in enumerate(pill_shapes):
        add_fly_in_animation(slide, pill, direction="fromBottom")
        if i < len(arrow_shapes):
            add_fade_animation(slide, arrow_shapes[i])

    add_fade_animation(slide, footer)
```

- [ ] **Step 2: Run and verify the complete deck**

```bash
python3 build_01_what_is_devops.py
```
Expected:
```
Saved: slides/pptx/01-what-is-devops.pptx  (7 slides)
```
Open the PPTX and verify all 7 slides render correctly.

- [ ] **Step 3: Commit**

```bash
git add build_01_what_is_devops.py slides/pptx/01-what-is-devops.pptx
git commit -m "feat: add slide 7 - today's journey pipeline pills"
```

---

## Task 9: Push to origin

- [ ] **Step 1: Push all commits**

```bash
cd /Users/I578376/Documents/Devops_Training/Internal-Repo
git push origin main
```
Expected: all commits pushed, `slides/pptx/01-what-is-devops.pptx` visible in remote repo.
