# Spec: "What is DevOps?" PPTX Slide Deck

**Date:** 2026-08-25
**Source content:** `slides/01-what-is-devops.md`
**Output:** `slides/pptx/01-what-is-devops.pptx` (overwrite existing)

---

## Overview

A 7-slide PowerPoint story deck for the SAP Scholar Program DevOps training day (Aug 28, 2026). Audience: new BSc/BTech scholars (CS, Data Science, AIML). Goal: set the DevOps culture and mindset in 30 minutes before touching any tool.

---

## Design Decisions

| Decision | Choice |
|----------|--------|
| Theme | Light background (`#ffffff` / `#f5f4ff`) |
| Accent colour | Indigo `#4f46e5` (primary), `#818cf8` (secondary), `#ede9fe` (card fill), `#c4b5fd` (muted) |
| Text colour | `#1e1b4b` (headings), `#4b5563` (body) |
| Layout mix | A (Visual-First) for title/opener/journey slides; C (Card Grid) for concept/comparison slides |
| Animations | Hybrid — fade/appear for text bullets; entrance motion (fly-in / zoom) for icons and cards; smooth Morph or Push transition between slides |
| Content density | Low — visuals and icons dominate, text is minimal (headline + short label only) |
| Slide size | Widescreen 16:9 |

---

## Slide Specifications

### Slide 1 — Title (Layout A — Visual-First)
- **Hero:** Large `∞` symbol, indigo, centred, fades in first (animation 1)
- **Title:** "What is DevOps?" — large bold, slides up (animation 2)
- **Subtitle:** "SAP Scholar Program · DevOps Track" — fades in (animation 3)
- **Tagline:** "*Culture first, tools second.*" — fades in italic (animation 4)
- **Background:** White with subtle indigo radial gradient at centre

### Slide 2 — The Problem: Dev vs Ops Silos (Layout C — Card Grid)
- **Headline:** "The Problem: Dev vs Ops Silos"
- **Left card:** 💻 DEV — "Wants change. Ship fast." — flies in from left (animation 1)
- **Centre:** ⚔️ conflict icon — fades in (animation 2)
- **Right card:** 🖥️ OPS — "Wants stability. No change." — flies in from right (animation 3)
- **Bottom quote:** *"It worked on my machine."* — fades in (animation 4)
- **Card style:** Indigo top border, `#ede9fe` fill

### Slide 3 — Traditional SDLC vs DevOps (Layout C — Split Comparison)
- **Headline:** "Traditional SDLC vs DevOps"
- **Two columns:** "Traditional" (grey, left) | "DevOps ✓" (indigo, right)
- **4 rows reveal one by one (animations 1–4):**
  1. Throws code over the wall → Dev + Ops share ownership
  2. Big, rare, risky releases → Small, frequent, safe releases
  3. Manual steps, human error → Automated, repeatable
  4. Blame when it breaks → Shared responsibility, fast fix
- Left column text: `#9ca3af` (muted grey); right column: `#4f46e5` (indigo)

### Slide 4 — DevOps is Culture First (Layout C — 4 Pillar Cards)
- **Headline:** "DevOps is Culture First"
- **4 cards zoom in one by one (animations 1–4):**
  1. 🤝 Collaboration — "Dev and Ops share goals and tools"
  2. 🤖 Automation — "If you do it twice, script it"
  3. ⚡ Fast Feedback — "Find problems in minutes, not weeks"
  4. 📈 Continuous Improvement — "Every cycle gets a little better"
- Card style: large emoji top, bold label, one-liner, `#ede9fe` fill, `#4f46e5` border

### Slide 5 — The DevOps Lifecycle: Infinity Loop (Layout A — Visual-First)
- **Headline:** "The DevOps Lifecycle"
- **Hero:** Animated infinity loop (∞) drawn with motion path or shape animation
  - Left loop (indigo `#4f46e5`): Plan → Code → Build → Test
  - Right loop (secondary `#818cf8`): Deploy → Release → Operate → Monitor
  - "DEV" label bottom-left; "OPS" label bottom-right
  - Each stage label pops in as the loop draws (8 animations total)
- **Footer:** "It's a loop, not a line — it never stops." fades in last

### Slide 6 — DevOps at SAP (Layout C — 4 Tool Cards)
- **Headline:** "How DevOps Shows Up at SAP"
- **4 cards fly in one by one (animations 1–4):**
  1. ☁️ SAP BTP — "Where cloud apps run"
  2. 🔧 SAP CI/CD Service — "Managed pipelines"
  3. 📦 Cloud-Native / K8s — "Containers at scale"
  4. 🔩 SAP Piper — "Reusable pipeline building blocks"
- Same card style as Slide 4

### Slide 7 — Today's Journey (Layout A — Visual-First)
- **Headline:** "Today's Journey"
- **Pipeline of pills appears one by one with arrows (animations 1–7):**
  `Code` → `Git` → `CI/CD` → `Docker` → `Cloud/BTP` → `Kubernetes` → `Monitoring`
- Pills: indigo fill `#4f46e5`, white text, rounded corners; arrows: `#818cf8`
- **Final state:** full pipeline glows / all pills fully opaque
- **Footer quote:** *"Every session today is one arrow in it. Let's go."* fades in

---

## Implementation Approach

Build using **python-pptx**. The existing `build_pptx.py` script in the repo is the reference; the new script (`build_01_what_is_devops.py`) will follow the same pattern.

Each slide is a function. Shapes are added programmatically with explicit positions (EMU units). Animations use `pptx.oxml` XML injection for entrance effects (fly-in = `p:fly`, zoom = `p:zoom`, fade = `p:fade`). Slide transitions use `p:transition` XML.

Output overwrites `slides/pptx/01-what-is-devops.pptx`.

---

## Files Affected

| File | Action |
|------|--------|
| `build_01_what_is_devops.py` | Create — builder script |
| `slides/pptx/01-what-is-devops.pptx` | Overwrite — output deck |

---

## Out of Scope

- Other session decks (02–07) — separate specs
- Speaker notes in the PPTX file (content is in the MD source)
- PDF export
