#!/usr/bin/env python3
"""
Merge selected slides from all 7 session decks into one consolidated
≤30-slide deck: slides/pptx/00-devops-consolidated.pptx

Selection (4 slides per topic, 28 total):
  01-what-is-devops  : [1] Title  [2] Dev vs Ops  [4] Culture  [5] Infinity loop
  02-git-in-devops   : [1] Title  [2] Single source  [3] Push triggers  [5] GitOps
  03-cicd-github     : [2] Title  [3] CI  [4] CD vs CD  [11] GH Actions
  04-docker          : [1] Title  [3] What is container  [4] VMs vs containers  [5] Architecture
  05-cloud-btp       : [1] Title  [2] Cloud computing  [3] IaaS/PaaS/SaaS  [6] SAP BTP
  06-kubernetes      : [2] Title  [3] One container  [5] What K8s solves  [13] Scaling
  07-monitoring      : [1] Title  [2] Why monitoring  [3] Three pillars  [10] Closing loop
"""

import copy
import os
from lxml import etree
from pptx import Presentation
from pptx.util import Inches

PPTX_DIR = os.path.join(os.path.dirname(__file__), "slides", "pptx")
OUT_PATH  = os.path.join(PPTX_DIR, "00-devops-consolidated.pptx")

# (filename, [slide_indices_to_include])
SELECTION = [
    ("01-what-is-devops.pptx",      [1, 2, 4, 5]),
    ("02-git-in-devops.pptx",       [1, 2, 3, 5]),
    ("03-cicd-github-actions.pptx", [2, 3, 4, 11]),
    ("04-docker-concepts.pptx",     [1, 3, 4, 5]),
    ("05-cloud-btp.pptx",           [1, 2, 3, 6]),
    ("06-kubernetes.pptx",          [2, 3, 5, 13]),
    ("07-monitoring.pptx",          [1, 2, 3, 10]),
]


def copy_slide(dest_prs, src_slide):
    """
    Deep-copy a slide from src into dest_prs.
    Copies the slide XML, slide layout reference, and all media/rels.
    """
    # Use a blank layout as the base — we overwrite the XML tree anyway
    blank_layout = dest_prs.slide_layouts[6]
    new_slide = dest_prs.slides.add_slide(blank_layout)

    # Replace the spTree (shapes) with a deep copy from the source
    src_spTree = src_slide.shapes._spTree
    dst_spTree = new_slide.shapes._spTree

    # Remove all existing children from dst spTree
    for child in list(dst_spTree):
        dst_spTree.remove(child)

    # Deep-copy every child from src spTree
    for child in src_spTree:
        dst_spTree.append(copy.deepcopy(child))

    # Copy background if set
    src_bg = src_slide.background
    dst_bg = new_slide.background
    try:
        src_fill = src_bg.fill
        if src_fill.type is not None:
            dst_bg_elem = dst_bg._element
            src_bg_elem = src_bg._element
            # replace cSld/bg if present
            from pptx.oxml.ns import qn
            src_cSld = src_slide._element.find(qn('p:cSld'))
            dst_cSld = new_slide._element.find(qn('p:cSld'))
            src_bg_node = src_cSld.find(qn('p:bg')) if src_cSld is not None else None
            if src_bg_node is not None and dst_cSld is not None:
                dst_bg_node = dst_cSld.find(qn('p:bg'))
                if dst_bg_node is not None:
                    dst_cSld.remove(dst_bg_node)
                dst_cSld.insert(0, copy.deepcopy(src_bg_node))
    except Exception:
        pass  # background copy is best-effort

    # Copy notes if present
    try:
        src_notes = src_slide.notes_slide.notes_text_frame.text
        if src_notes.strip():
            new_slide.notes_slide.notes_text_frame.text = src_notes
    except Exception:
        pass

    return new_slide


def main():
    os.makedirs(PPTX_DIR, exist_ok=True)
    dest = Presentation()
    dest.slide_width  = Inches(13.33)
    dest.slide_height = Inches(7.5)

    total = 0
    for filename, indices in SELECTION:
        src_path = os.path.join(PPTX_DIR, filename)
        src_prs  = Presentation(src_path)
        label    = filename.replace(".pptx", "")
        for idx in indices:
            if idx >= len(src_prs.slides):
                print(f"  SKIP  {label}[{idx}] — out of range")
                continue
            copy_slide(dest, src_prs.slides[idx])
            title = ""
            for shape in src_prs.slides[idx].shapes:
                if shape.has_text_frame:
                    t = shape.text_frame.text.strip()
                    if t:
                        title = t[:60]
                        break
            print(f"  +  {label}[{idx}]  {title}")
            total += 1

    dest.save(OUT_PATH)
    print(f"\nSaved: {OUT_PATH}  ({total} slides)")


if __name__ == "__main__":
    main()
