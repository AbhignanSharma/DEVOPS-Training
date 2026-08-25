# Open Items — Resolved

The draft plan listed five open items. Here is the decision and rationale for each, so trainers and co-trainers are aligned before Aug 28.

---

## 1. GitHub Actions + SAP Piper scope
**Decision:** GitHub Actions is the **live, hands-on** CI/CD tool. Scholars fork the sample repo, push a change, and watch a real Actions run go green/red on github.com. **SAP Piper is awareness-only** — 1–2 slides + a verbal placement ("SAP's library of reusable pipeline steps"), no live demo.
**Rationale:** GitHub Actions is zero-setup and immediately visible, which makes the CI concept concrete. Piper depth would cost time without hands-on payoff for a first-day audience. Materials: `labs/github-actions/`, slide 12 of `slides/03`.

## 2. Kubernetes cluster setup approach
**Decision:** **Trainer machine only.** The cluster runs locally on the lead trainer's MacBook (Docker Desktop's built-in Kubernetes, or `kind`/`minikube`), projected to the room. Scholars watch; they do not install a cluster.
**Rationale:** Matches the hosting team's explicit guidance ("if setting up a local cluster on all scholar machines is time-consuming, demonstrate it on your own system"). Avoids 20+ fragile setups eating the session. Materials: `labs/kubernetes/` + `DEMO-SCRIPT.md`. Fallback: Killercoda browser scenario.

## 3. Quiz format and evaluation
**Decision:** A **10-question multiple-choice quiz** with an answer key and short explanations, usable as a handout or run verbally during the recap. Plus a verbal "tell the story" bonus.
**Rationale:** Quick, low-pressure knowledge check that reinforces the day's narrative rather than testing trivia. Materials: `quiz/QUIZ.md`, `quiz/ANSWER-KEY.md`.

## 4. Hands-on prerequisites and setup
**Decision:** Scholars pre-install **Docker Desktop** and confirm a **GitHub account** + sample-repo access before the day. They do **not** install Node, Python, kubectl, or a cluster. Trainers pre-build demo images and enable the local K8s cluster.
**Rationale:** Minimises install friction on the day; Docker covers the app runtimes, K8s is trainer-side. Full checklist: `trainer/PREREQUISITES.md`.

## 5. Student pre-session instructions
**Decision:** A single, friendly pre-session doc sent a few days before, with a verify step (`docker run hello-world`) and the repo link.
**Rationale:** Catches setup problems *before* the session, not during it. Material: `trainer/STUDENT-PRE-SESSION.md`.

---

## Also decided
- **Sample stack:** both **Node.js and Python** Hello World apps provided — scholars pick their comfort language; the pipeline builds both. Materials: `labs/docker/node-app/`, `labs/docker/python-app/`.
- **Jenkins:** included as **optional bonus/reference only** (the hosting team mentioned it, but the agenda uses GitHub Actions). A side-by-side comparison makes the "concepts are tool-independent" point in ~60 seconds. Material: `bonus/jenkins/`.
- **Slides:** delivered as content-first `.pptx` (plus Markdown source) — trainer applies their own template/branding.

## Still to confirm with co-trainer / hosting team
- Session-by-session role split between lead and co-trainer (draft leaves this "to be confirmed separately").
- Final sample-repo URL to embed in `STUDENT-PRE-SESSION.md`.
- Whether the room's WiFi reliably supports ~20 scholars pushing to GitHub simultaneously (affects the live Actions demo — have screenshots ready regardless).
