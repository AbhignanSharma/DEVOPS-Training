# Prerequisites & Setup Checklist

Two audiences: **trainers** (must be fully ready) and **scholars** (need a few things pre-installed). Verify trainer items the night before.

---

## TRAINER checklist (do the night before)

### 1. Docker
- [ ] Docker Desktop installed and running
- [ ] `docker --version` works
- [ ] `docker info` runs without error
- [ ] Demo images pre-built:
  ```bash
  docker build -t training-node-app:demo labs/docker/node-app
  docker build -t training-python-app:demo labs/docker/python-app
  ```

### 2. Kubernetes (runs on YOUR machine only)
- [ ] Docker Desktop → Settings → **Kubernetes → Enable Kubernetes** (wait for green)
- [ ] `kubectl cluster-info` works
- [ ] `kubectl get nodes` shows 1 node, `Ready`
- [ ] Full demo dry-run completed and torn down (see RUNBOOK pre-flight)
- [ ] *(If using `kind` instead of Docker Desktop K8s:)* `kind load docker-image training-node-app:demo`

### 3. GitHub
- [ ] Sample repo pushed to GitHub and **accessible to scholars** (public, or they have access)
- [ ] **Actions enabled** on the repo (Settings → Actions)
- [ ] At least one green run already in the Actions tab (so you can show history)
- [ ] Screenshots captured of a **green** and a **red** run (fallback material)

### 4. Presentation & room
- [ ] Slides ready (`slides/pptx/` or your own deck)
- [ ] Projector / screen mirroring tested
- [ ] Terminal font size bumped up (readable from the back)
- [ ] A realistic **Grafana dashboard** ready to show (screenshot or live) for the monitoring session
- [ ] WiFi verified

### 5. Optional (bonus Jenkins)
- [ ] Only if you plan to show it — see `bonus/jenkins/README.md`. A screenshot is enough.

---

## SCHOLAR checklist (send before Aug 28 — see STUDENT-PRE-SESSION.md)

Scholars are on **MacBook M5 (Apple Silicon)**.

- [ ] **Docker Desktop** installed and verified (`docker run hello-world` works)
- [ ] **GitHub account** created, and access to the sample repo confirmed
- [ ] Git configured (from the Aug 12 session — should already be done)
- [ ] Sample repo **forked or cloned** locally
- [ ] A code editor (VS Code recommended)

> Scholars do **not** need Node, Python, kubectl, or a local cluster installed. Docker handles the app runtimes; Kubernetes is demonstrated on the trainer's machine only.

---

## Distribution before Aug 28

- [ ] Share the sample repo link with all scholars
- [ ] Send `STUDENT-PRE-SESSION.md` (adapt as an email)
- [ ] Ask scholars to confirm `docker run hello-world` works **before** the session
- [ ] Have a couple of spare setups / buddy plan for scholars whose Docker fails

---

## Known gotchas on Apple Silicon (M-series)

- Some images are `amd64`-only and emulate slowly. Our sample images use official Node/Python images with `arm64` builds — verified to build natively. No action needed.
- If a scholar hits `platform mismatch`, add `--platform linux/amd64` to the build — but our images don't require it.
- Docker Desktop must have enough resources (Settings → Resources): 2+ CPUs, 4GB+ RAM is plenty here.
