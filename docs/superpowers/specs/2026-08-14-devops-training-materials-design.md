# DevOps Scholar Training — Materials Design

**Date:** 2026-08-14
**Author:** Lead trainer prep (with Claude)
**Training date:** Thursday, 2026-08-28, 9:00 AM – 4:30 PM
**Audience:** New SAP Scholars — BSc/BTech (CS, Data Science, AIML). Prior: Git (Aug 12), CNDJ (Aug 24–27).

## Goal

Produce a complete, ready-to-use set of training materials so the lead trainer can deliver the
full-day DevOps session with confidence: slides for every session, working hands-on labs,
a day-of runbook, prerequisites/setup docs, a quiz, and resolutions for all open items.

## Learning narrative (spine of the day)

```
Code → Git → CI/CD (GitHub Actions) → Docker → Cloud / BTP → Kubernetes → Monitoring
```

Every deliverable reinforces this single story. Recurring callback line:
*"The image you built in the Docker lab? Kubernetes is what runs it in production."*

## Locked decisions

| Topic | Decision |
|-------|----------|
| Sample stack | BOTH Node.js and Python Hello World apps |
| GitHub Actions demo | LIVE on real GitHub — scholars fork/clone + push, watch real runs |
| Kubernetes cluster | TRAINER MACHINE ONLY — local cluster on trainer MacBook, projected |
| SAP Piper | Awareness only (1–2 slides + verbal, no live demo) |
| Quiz | ~10 MCQs + answer key with explanations |
| Jenkins | Optional BONUS example only (main agenda uses GH Actions) |
| Slide format | Actual .pptx (content-first, minimal styling) + Markdown source |
| Devices | Scholars on MacBook M5 |

## Deliverable structure

```
Devops_Training/
├── README.md                         # Master index + how to use on the day
├── slides/                           # Markdown source, one file per session
│   ├── 01-what-is-devops.md
│   ├── 02-git-in-devops.md
│   ├── 03-cicd-github-actions.md
│   ├── 04-docker-concepts.md
│   ├── 05-cloud-btp.md
│   ├── 06-kubernetes.md
│   └── 07-monitoring.md
├── slides/pptx/                      # Generated .pptx decks (one per session)
├── build_pptx.py                     # Script that generates the .pptx from content
├── labs/
│   ├── docker/
│   │   ├── node-app/{app.js, package.json, Dockerfile, .dockerignore}
│   │   ├── python-app/{app.py, requirements.txt, Dockerfile, .dockerignore}
│   │   └── LAB-GUIDE.md
│   ├── github-actions/
│   │   ├── .github/workflows/ci.yml
│   │   └── WALKTHROUGH.md
│   └── kubernetes/
│       ├── deployment.yaml
│       ├── service.yaml
│       └── DEMO-SCRIPT.md
├── bonus/
│   └── jenkins/{Jenkinsfile, README.md}
├── trainer/
│   ├── RUNBOOK.md                    # Day-of playbook: timing, commands, expected output, fallbacks
│   ├── PREREQUISITES.md              # Trainer + scholar setup checklist
│   └── STUDENT-PRE-SESSION.md        # Pre-Aug-28 instructions for scholars
├── quiz/
│   ├── QUIZ.md
│   └── ANSWER-KEY.md
└── OPEN-ITEMS-RESOLVED.md
```

## Design notes

1. **One sample repo, two languages.** The `labs/` Node and Python apps are the same Hello World
   web server. The `github-actions/ci.yml` builds/tests them, and the same Dockerfiles are used in
   the Docker lab — so the pipeline, the container, and the K8s deployment all reference identical code.

2. **Slides are content-first.** `.pptx` files carry title + structured bullets + speaker notes.
   No theming/branding effort — the trainer applies their own template. Markdown is the source of truth;
   `build_pptx.py` regenerates decks so content edits are cheap.

3. **Runbook is the centerpiece.** For each time slot: objective, key talking beats, exact live commands,
   expected output, timing checkpoint, and a fallback if something fails (e.g. Play with Docker,
   Killercoda, pre-recorded output).

4. **Kubernetes demo targets the trainer's Mac.** `deployment.yaml`/`service.yaml` + a scripted
   sequence: deploy → scale to 3 → delete a pod → watch self-heal. Assumes Docker Desktop K8s or kind.

5. **Prerequisites split** into trainer-side (cluster, Jenkins optional, projector) and scholar-side
   (Docker Desktop, GitHub account, sample repo access) so nothing blocks the hands-on.

## Success criteria

- Trainer can run the entire day from `trainer/RUNBOOK.md` alone.
- Every hands-on artifact actually builds/runs on macOS (Apple Silicon).
- All five draft "Open Items" have a written resolution.
- Scholars receive one clear pre-session instruction doc.

## Out of scope

- Slide theming/branding/visual polish (trainer applies own template).
- Live SAP Piper execution, Helm/Ingress/RBAC/persistent volumes (matches draft's out-of-scope).
- Provisioning real cloud/BTP resources.
