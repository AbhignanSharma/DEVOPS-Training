# Trainer Runbook — DevOps Scholar Training

**Date:** Thursday, 2026-08-28 · **9:00 AM – 4:30 PM** · **Lead trainer playbook.**

This is your single source of truth for the day. Each session block has: timing, what to do, exact commands, expected output, and a fallback. Keep this open on a second screen.

---

## The one thing to remember

Every session is one arrow in this line. Keep saying it:
```
Code → Git → CI/CD → Docker → Cloud/BTP → Kubernetes → Monitoring
```
Recurring callback: **"The image you built in the Docker lab? Kubernetes runs it in production."**

---

## Timing at a glance

| Time | Session | Slides | Live? |
|------|---------|--------|-------|
| 9:00–9:30 | What is DevOps | `slides/01` | Draw infinity loop |
| 9:30–9:50 | Git's role | `slides/02` | — (strict 20 min) |
| 9:50–11:00 | CI/CD + GitHub Actions | `slides/03` | **Live Actions demo** |
| 11:00–11:15 | ☕ Break | — | — |
| 11:15–12:00 | Docker concepts | `slides/04` | Show Dockerfile (don't run) |
| 12:00–12:45 | 🍽 Lunch | — | — |
| 12:45–1:15 | **Docker hands-on** | `labs/docker/LAB-GUIDE.md` | **Scholars build** |
| 1:15–1:45 | Cloud & BTP | `slides/05` | — (tight) |
| 1:45–3:00 | Kubernetes | `slides/06` | **Live K8s demo** |
| 3:00–3:15 | ☕ Break | — | — |
| 3:15–3:55 | Monitoring | `slides/07` | Grafana dashboard demo |
| 3:55–4:30 | Recap + Q&A + quiz | this file, below | Conversation-led |

---

## Pre-flight (the night before / 30 min before)

Run through `trainer/PREREQUISITES.md` fully. Minimum green-light checks:

```bash
# Docker
docker --version && docker info >/dev/null && echo "Docker OK"

# Build the demo images you'll need
docker build -t training-node-app:demo labs/docker/node-app
docker build -t training-python-app:demo labs/docker/python-app

# Kubernetes cluster (Docker Desktop → enable Kubernetes)
kubectl cluster-info
kubectl get nodes            # expect 1 node, Ready

# Dry-run the K8s demo end to end (then tear down)
kubectl apply -f labs/kubernetes/deployment.yaml
kubectl apply -f labs/kubernetes/service.yaml
kubectl get pods
curl localhost:30080
kubectl delete -f labs/kubernetes/service.yaml
kubectl delete -f labs/kubernetes/deployment.yaml
```

Also confirm: GitHub repo is public/accessible to scholars, Actions are enabled, projector/screen mirroring works, WiFi is solid.

---

## 9:00–9:30 · What is DevOps
- Open with the **restaurant kitchen** analogy (chefs vs waiters in silos).
- **Draw the infinity loop live** — leave it on the board all day; fill in tools as you go.
- End with the journey preview line.
- **Checkpoint:** loop drawn, energy up, done by 9:30.

## 9:30–9:50 · Git's role  *(STRICT 20 min)*
- Start with the question: **"Who remembers what a pull request does?"**
- Build the push→pipeline arrow. This is a bridge, not a Git lesson.
- Park any Git command questions for the break.
- **Checkpoint:** hard stop 9:50, transition straight into CI/CD.

## 9:50–11:00 · CI/CD + GitHub Actions  *(the morning highlight)*
- Part A concepts (25) → Part B pipeline anatomy (20) → Part C GitHub Actions (25).
- Open `labs/github-actions/.github/workflows/ci.yml`; walk it with `WALKTHROUGH.md`.
- **LIVE DEMO sequence:**
  1. Show Actions tab, a prior green run.
  2. Edit greeting in `app.js`, commit, push (or have a scholar push).
  3. Refresh Actions → yellow → green. Expand steps, show logs.
  4. Break a test on purpose → push → **red** → open the failed step.
  5. Fix → green.
- **Expected:** run appears within seconds of push; green run ~1–2 min.
- **Fallback:** if Actions/network fails, walk the YAML + show pre-captured screenshots of a green and a red run (capture these during pre-flight).
- **Checkpoint:** every scholar has seen a real run go green AND red.

## 11:15–12:00 · Docker concepts
- VM-vs-container diagram (slide 4). Shipping-container analogy.
- Show the Dockerfile (slide 6 / `labs/docker/node-app/Dockerfile`) — **do NOT run it.**
- End on the pipeline→image→registry connection.

## 12:45–1:15 · Docker hands-on  *(scholars build)*
- Hand out `labs/docker/LAB-GUIDE.md`. Scholars pick Node **or** Python.
- Commands they run: `docker build -t my-app .` → `docker run -d -p 8080:8080 --name my-running-app my-app` → `curl localhost:8080` → `docker stop/rm`.
- **You + co-trainer circulate.** If a scholar's setup is broken after **5 minutes**, pair them with a working neighbour — don't let one machine block the room.
- **Fallback:** Play with Docker → https://labs.play-with-docker.com
- End with a 5-min debrief. **Goal is confidence, not perfection.**

## 1:15–1:45 · Cloud & BTP  *(keep tight)*
- Pizza analogy for IaaS/PaaS/SaaS. Regions/AZs = resilience.
- The whole job of this session: land the question **"where does Kubernetes run?"**
- **Checkpoint:** don't overrun — K8s needs its full 75 min.

## 1:45–3:00 · Kubernetes  *(live demo)*
- Build concepts as answers to the 4 problems (slide 3).
- **LIVE DEMO — full script in `labs/kubernetes/DEMO-SCRIPT.md`:**
  ```bash
  kubectl apply -f labs/kubernetes/deployment.yaml
  kubectl apply -f labs/kubernetes/service.yaml
  kubectl get pods
  curl localhost:30080
  kubectl scale deployment hello-devops --replicas=3
  kubectl get pods            # watch it become 3
  kubectl get pods -w         # in one pane
  kubectl delete pod <name>   # in another — watch it heal
  ```
- **Expected:** 3 pods Running; deleted pod auto-replaced within seconds.
- **Fallback:** Killercoda → https://killercoda.com/playgrounds/scenario/kubernetes ; or pre-captured output.
- **Checkpoint:** scholars have SEEN a killed pod come back by itself.

## 3:15–3:55 · Monitoring
- Three pillars with the car analogy (dashboard / black box / GPS).
- Show a real/realistic **Grafana dashboard**; point at panels.
- SLI/SLO/SLA in one line each.
- **Re-draw the full infinity loop**, place monitoring at the feedback point — closes the day visually.

## 3:55–4:30 · Recap + Q&A + Quiz
- Walk the lifecycle diagram once more — **scholars explain each stage, not you.**
- Tool-to-stage table:

  | Stage | Tool |
  |-------|------|
  | Source of truth + trigger | Git |
  | Automate build/test/deploy | GitHub Actions |
  | Package the app | Docker |
  | Provide infrastructure | Cloud / SAP BTP |
  | Run containers in production | Kubernetes |
  | Know the system is healthy | Monitoring |

- Run the MCQ quiz (`quiz/QUIZ.md`) — or use it verbally. Answers in `quiz/ANSWER-KEY.md`.
- Ask each scholar: **"Name one thing from today you'd explore further."**
- Point to resources: Docker docs, kubernetes.io, GitHub Actions docs, SAP BTP docs, Killercoda.
- **End energisingly — they should leave feeling capable, not overwhelmed.**

---

## Universal fallbacks

| If this fails | Do this |
|---------------|---------|
| WiFi drops | Switch to pre-captured screenshots/recordings; keep talking through the concept |
| Docker won't start (yours) | Restart Docker Desktop; worst case use Play with Docker on screen |
| K8s cluster dies | Killercoda browser scenario, or pre-captured output |
| GitHub Actions unavailable | Walk the YAML + screenshots of green/red runs |
| Running behind | Cloud session is the compressible one; never cut the K8s demo |
