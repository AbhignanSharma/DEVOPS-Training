# Session 3 — CI/CD Pipelines + GitHub Actions

**9:50 – 11:00 (70 min)** · Concept walkthrough + live YAML demo · **Goal:** understand what a pipeline does and how GitHub Actions implements it.

---

# PART A — CI/CD Concepts (25 min)

## Slide 1 — Title
**CI/CD — Automating the path from code to production**

**Speaker note:** "Git fired a trigger. Now we build the machine that responds to it."

## Slide 2 — Continuous Integration (CI)
- **Every** code merge is **automatically validated** — built and tested.
- Small changes, integrated often, caught early.
- If your change breaks something, you know in minutes.

**Speaker note:** Contrast with the old way: merging everyone's work once a month = "integration hell." CI makes integration a non-event.

## Slide 3 — Continuous Delivery vs Continuous Deployment
| Continuous **Delivery** | Continuous **Deployment** |
|-------------------------|---------------------------|
| Every change is *ready* to release | Every change *is* released |
| A human clicks "deploy" | No human — fully automatic |
| Safety gate before prod | Maximum speed |

**Speaker note:** Both are "CD." The difference is that one last manual approval step. Most teams start with Delivery.

## Slide 4 — Why CI/CD exists
- Catch bugs **early** (cheap to fix).
- **Eliminate** manual, error-prone steps.
- **Faster, safer** releases — many times a day, not once a quarter.

## Slide 5 — Environments
```
Development → Staging → Production
   (build/    (prod-like   (real
    test)      testing)     users)
```
- Each environment is a safety net before the next.
- Staging looks like prod so surprises happen *there*, not in front of users.

---

# PART B — Anatomy of a Pipeline (20 min)

## Slide 6 — The stages
```
Trigger → Build → Test → Code Quality → Security Scan → Artifact → Deploy
```

## Slide 7 — Each stage explained
- **Trigger** — a push or pull request kicks it off.
- **Build** — compile code, resolve dependencies.
- **Test** — unit + integration tests run automatically.
- **Code quality** — linting, coverage thresholds.
- **Security scan** — dependency vulnerabilities, static analysis (SAST).
- **Artifact** — the packaged output, stored in an artifact registry.
- **Deploy** — push the artifact to the target environment.

**Speaker note:** Walk left to right. Emphasise: if any stage fails, the pipeline stops — bad code never reaches users. Point back to the environments slide for where "deploy" goes.

---

# PART C — GitHub Actions Walkthrough (25 min)

## Slide 8 — What is GitHub Actions?
- CI/CD **built directly into GitHub** — no separate server to run.
- You describe your pipeline in a YAML file inside your repo.
- GitHub runs it for you on fresh cloud machines, on every push.

## Slide 9 — Key concepts
- **Workflow** — the whole pipeline (a `.yml` file in `.github/workflows/`).
- **Trigger (`on:`)** — what starts it (push, pull_request…).
- **Job** — a group of steps running on one machine.
- **Step** — a single task (run a command, or use a pre-built action).
- **Runner** — the fresh machine the job runs on.

## Slide 10 — Read a real workflow
> **Switch to the file `labs/github-actions/.github/workflows/ci.yml` and walk it line by line.**
> Full script: `labs/github-actions/WALKTHROUGH.md`

Map each part back to the pipeline stages from Part B:
```
on:            → Trigger
npm install    → Build (resolve deps)
npm test       → Test
npm run build  → Artifact
docker build   → connects CI to Docker
```

## Slide 11 — LIVE DEMO
1. Show the repo's **Actions** tab (a previous green run).
2. Push a small change → watch a new run go yellow → green.
3. Break a test on purpose → watch it go **red** → read the error.
4. Fix → green again.

**Speaker note:** This is the highlight of the morning. Scholars push to the real repo and watch real runs. Takeaway: *"You ran nothing locally — GitHub did it all the moment you pushed."*

## Slide 12 — SAP Piper (awareness only)
- SAP's open-source library of **reusable pipeline steps** for SAP tech stacks.
- Teams *call* ready-made Piper steps instead of writing every step by hand.
- Analogy: *"`uses: actions/checkout` is a reusable step someone wrote. Piper is a whole library of those, tuned for SAP."*

**Speaker note:** ~2 minutes. No live demo. Just place it on the map.

## Slide 13 — Bridge to Docker
> The pipeline's last step built a **Docker image**.
> **Next: what exactly is that image, and why does it solve "works on my machine"?**
