# DevOps Scholar Training — Materials

Everything needed to deliver the full-day DevOps session for SAP Scholars.
**Date:** Thursday, 2026-08-28 · 9:00 AM – 4:30 PM · Lead-trainer package.

> **Start here on the day:** open [`trainer/RUNBOOK.md`](trainer/RUNBOOK.md) — it drives the entire session.

---

## The story of the day

```
Code → Git → CI/CD (GitHub Actions) → Docker → Cloud/BTP → Kubernetes → Monitoring
```
Every session is one arrow. Recurring line: *"The image you built in the Docker lab? Kubernetes runs it in production."*

---

## What's in here

| Folder | What it is |
|--------|------------|
| [`trainer/`](trainer/) | **Day-of runbook, prerequisites, and the pre-session note for scholars.** Read first. |
| [`slides/`](slides/) | Session content in Markdown (source of truth), one file per session. |
| [`slides/pptx/`](slides/pptx/) | Generated `.pptx` decks (content-first, apply your own template). |
| [`labs/docker/`](labs/docker/) | Node.js + Python Hello World apps, Dockerfiles, and the scholar lab guide. |
| [`labs/github-actions/`](labs/github-actions/) | The CI workflow scholars push, plus a line-by-line walkthrough. |
| [`labs/kubernetes/`](labs/kubernetes/) | Deployment/Service manifests + the trainer demo script. |
| [`bonus/jenkins/`](bonus/jenkins/) | Optional reference: same pipeline in Jenkins. |
| [`quiz/`](quiz/) | 10-question MCQ + answer key. |
| [`OPEN-ITEMS-RESOLVED.md`](OPEN-ITEMS-RESOLVED.md) | Decisions on every open item from the draft plan. |
| `build_pptx.py` | Regenerates the `.pptx` decks from the Markdown slides. |

---

## Session → material map

| Time | Session | Slides | Hands-on / demo |
|------|---------|--------|-----------------|
| 9:00 | What is DevOps | `slides/01` | draw the infinity loop |
| 9:30 | Git's role | `slides/02` | — |
| 9:50 | CI/CD + GitHub Actions | `slides/03` | `labs/github-actions/` (live) |
| 11:15 | Docker concepts | `slides/04` | show Dockerfile |
| 12:45 | Docker hands-on | — | `labs/docker/LAB-GUIDE.md` (scholars) |
| 1:15 | Cloud & BTP | `slides/05` | — |
| 1:45 | Kubernetes | `slides/06` | `labs/kubernetes/DEMO-SCRIPT.md` (live) |
| 3:15 | Monitoring | `slides/07` | Grafana dashboard |
| 3:55 | Recap + Q&A | RUNBOOK | `quiz/` |

---

## Editing the slides

The Markdown files in `slides/` are the source of truth. After editing, regenerate the decks:

```bash
python3 build_pptx.py
```

(Requires `python-pptx`: `pip install python-pptx`.)

---

## Quick verification (optional)

Confirm the sample apps and images work on your machine:

```bash
# apps pass their own smoke tests
node labs/docker/node-app/test.js
python3 labs/docker/python-app/test_app.py

# images build and run
docker build -t training-node-app labs/docker/node-app
docker run --rm -p 8080:8080 training-node-app   # then curl localhost:8080
```

---

## Before Aug 28 — trainer TODO

- [ ] Fill the sample-repo URL into `trainer/STUDENT-PRE-SESSION.md` and send it out
- [ ] Complete the trainer checklist in `trainer/PREREQUISITES.md`
- [ ] Do a full dry-run of the K8s demo (`labs/kubernetes/DEMO-SCRIPT.md`)
- [ ] Capture screenshots of green + red GitHub Actions runs (fallback)
- [ ] Confirm role split with your co-trainer
