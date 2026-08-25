#!/usr/bin/env python3
"""Generate content-first .pptx decks from the slide Markdown files.

Parsing rules (kept simple and predictable):
  - `# ...`        -> deck title / session heading (first one becomes the title slide subtitle)
  - `## Slide N ...`-> a new slide; text after the em-dash/– is the slide title
  - `# PART ...`   -> a section-divider slide
  - bullet lines (`- ` / `* `)     -> bullet points on the current slide
  - fenced ``` blocks              -> kept verbatim as a monospaced bullet block
  - tables (| ... |)               -> flattened to "col | col" bullet lines
  - **Speaker note:** lines        -> added to the slide's notes, not the body

Styling is intentionally minimal — content only. Apply your own template later.
"""

import glob
import os
import re

from pptx import Presentation
from pptx.util import Pt

SLIDES_DIR = os.path.join(os.path.dirname(__file__), "slides")
OUT_DIR = os.path.join(SLIDES_DIR, "pptx")


def clean(text: str) -> str:
    """Strip markdown emphasis markers for cleaner slide text."""
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = re.sub(r"`(.+?)`", r"\1", text)
    text = text.replace("**", "").replace("`", "")
    return text.strip()


def split_title(heading: str) -> str:
    """From '## Slide 3 — VMs vs Containers' get 'VMs vs Containers'."""
    for sep in (" — ", " – ", " - "):
        if sep in heading:
            return heading.split(sep, 1)[1].strip()
    # fall back: drop the 'Slide N' prefix if present
    return re.sub(r"^Slide\s+\d+\s*", "", heading).strip() or heading


class SlideBuf:
    def __init__(self, title):
        self.title = title
        self.body = []   # list of strings (bullets / code / table rows)
        self.notes = []  # list of speaker-note strings

    def has_content(self):
        return bool(self.body or self.notes)


def parse(md_path):
    """Return (deck_title, [SlideBuf, ...])."""
    deck_title = os.path.basename(md_path)
    slides = []
    cur = None
    in_code = False
    code_lines = []

    with open(md_path, encoding="utf-8") as fh:
        lines = fh.readlines()

    # deck title from the first "# " heading
    for ln in lines:
        if ln.startswith("# ") and not ln.startswith("# PART"):
            deck_title = clean(ln[2:])
            break

    for raw in lines:
        line = raw.rstrip("\n")

        # code fences
        if line.strip().startswith("```"):
            if in_code:
                if cur is not None and code_lines:
                    cur.body.append(("code", "\n".join(code_lines)))
                code_lines = []
                in_code = False
            else:
                in_code = True
            continue
        if in_code:
            code_lines.append(line)
            continue

        # PART divider -> its own slide
        if line.startswith("# PART"):
            if cur and cur.has_content():
                slides.append(cur)
            cur = SlideBuf(clean(line[2:]))
            slides.append(cur)
            cur = SlideBuf("(continued)")
            continue

        # top-level '# ' (deck title / session line) — skip as slide body
        if line.startswith("# ") and not line.startswith("## "):
            continue

        # new slide
        if line.startswith("## "):
            if cur and cur.has_content():
                slides.append(cur)
            cur = SlideBuf(split_title(clean(line[3:])))
            continue

        if cur is None:
            continue

        # speaker notes
        note_match = re.match(r"\*\*Speaker note.*?:\*\*\s*(.*)", line)
        if note_match:
            cur.notes.append(note_match.group(1).strip())
            continue

        # bullets
        if re.match(r"^\s*[-*]\s+", line):
            cur.body.append(("bullet", clean(re.sub(r"^\s*[-*]\s+", "", line))))
            continue

        # table rows -> flatten (skip separator rows like |---|)
        if line.strip().startswith("|") and line.strip().endswith("|"):
            if re.match(r"^\s*\|[\s:|-]+\|\s*$", line):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            cur.body.append(("bullet", clean("  |  ".join(cells))))
            continue

        # blockquote -> bullet
        if line.strip().startswith(">"):
            txt = clean(line.strip().lstrip(">").strip())
            if txt:
                cur.body.append(("bullet", txt))
            continue

        # plain non-empty line -> bullet (rare)
        if line.strip():
            cur.body.append(("bullet", clean(line.strip())))

    if cur and cur.has_content():
        slides.append(cur)

    return deck_title, slides


def build_deck(md_path):
    deck_title, slides = parse(md_path)
    prs = Presentation()

    # title slide
    title_layout = prs.slide_layouts[0]
    s = prs.slides.add_slide(title_layout)
    s.shapes.title.text = deck_title
    if s.placeholders[1].has_text_frame:
        s.placeholders[1].text = "SAP Scholar DevOps Training"

    content_layout = prs.slide_layouts[1]
    for sb in slides:
        slide = prs.slides.add_slide(content_layout)
        slide.shapes.title.text = sb.title or ""
        body = slide.placeholders[1].text_frame
        body.clear()
        first = True
        for kind, text in sb.body:
            if first:
                p = body.paragraphs[0]
                first = False
            else:
                p = body.add_paragraph()
            p.text = text
            if kind == "code":
                for r in p.runs:
                    r.font.name = "Courier New"
                    r.font.size = Pt(12)
        if sb.notes:
            slide.notes_slide.notes_text_frame.text = "\n".join(sb.notes)

    out = os.path.join(OUT_DIR, os.path.splitext(os.path.basename(md_path))[0] + ".pptx")
    prs.save(out)
    return out, len(slides) + 1


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    md_files = sorted(glob.glob(os.path.join(SLIDES_DIR, "*.md")))
    for md in md_files:
        out, n = build_deck(md)
        print(f"  {os.path.basename(out):40s} {n} slides")
    print(f"Done. {len(md_files)} decks in {OUT_DIR}")


if __name__ == "__main__":
    main()
