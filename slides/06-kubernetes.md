# Session 6 — Kubernetes & Container Orchestration

**1:45 – 3:00 (75 min)** · Concept build-up + live demo · **Goal:** explain why Kubernetes exists and how it manages containers at scale. **Build each concept as the solution to a specific problem.**

---

# PART A — Why Kubernetes? (15 min)

## Slide 1 — Title
**Kubernetes — running containers at scale**
*a.k.a. "K8s"*

**Speaker note:** Callback: "You built a container. You ran ONE, by hand. Now imagine production."

## Slide 2 — One container is easy. Hundreds isn't.
- Running `docker run` once, on your laptop? Fine.
- Running hundreds across many machines, 24/7, under real traffic? Not fine by hand.

## Slide 3 — Problems without orchestration
- A container crashes at 3am → **who restarts it?**
- Traffic spikes → **who adds more copies?**
- A machine dies → **who moves the work elsewhere?**
- New version → **how do you update with zero downtime?**

**Speaker note:** Let these sink in — each one is a problem K8s will solve in the next slides. Frame K8s as "the answer to all four."

## Slide 4 — What Kubernetes solves
- **Automated deployment** — declare what you want; K8s makes it happen.
- **Scaling** — add/remove copies automatically.
- **Self-healing** — restarts failed containers on its own.
- **Load balancing** — spreads traffic across copies.

---

# PART B — Core Concepts (30 min)

## Slide 5 — Cluster & Node
```
        ┌──────────── CLUSTER ────────────┐
        │  Control Plane  (the brain)      │
        │  ┌────────┐  ┌────────┐          │
        │  │ Node 1 │  │ Node 2 │  ...     │
        │  └────────┘  └────────┘          │
        └──────────────────────────────────┘
```
- **Cluster** — the whole K8s environment (control plane + workers).
- **Node** — a machine (VM or physical) that runs your workloads.

**Speaker note:** Control plane = the manager deciding what runs where. Nodes = the workers that actually run containers.

## Slide 6 — Pod
- **Pod** — the **smallest deployable unit** in Kubernetes.
- Wraps one (or a few tightly-coupled) containers.
- You don't run containers directly in K8s — you run **pods**.

**Speaker note:** "Think of a pod as a wrapper around your container that K8s knows how to manage."

## Slide 7 — Deployment
- A **Deployment** declares your **desired state**: *"I want 3 replicas of this app running."*
- K8s constantly works to make reality match that.
- You change the number; K8s does the rest.

**Speaker note:** This is the heart of the "declarative" idea — you say WHAT you want, not HOW. Point forward to the demo: "We'll literally write `replicas: 3` and watch it obey."

## Slide 8 — Service
- Pods are **ephemeral** — they die and get replaced with new IPs.
- A **Service** gives them **one stable address** and **load-balances** across them.
- Internal (pod-to-pod) or external (reachable from outside).

**Speaker note:** Analogy: pods are like call-centre agents who come and go; the Service is the single phone number that always routes you to an available one.

## Slide 9 — ConfigMap & Secret (brief)
- **ConfigMap** — configuration kept **separate from code**.
- **Secret** — same idea, for sensitive values (passwords, keys).
- Change config without rebuilding the image.

**Speaker note:** Awareness only — one line each. Don't go deep.

---

# PART C — Key Capabilities (15 min)

## Slide 10 — Scaling
- **Horizontal Pod Autoscaler** adds pods automatically as load rises.
- More traffic → more pods → traffic spread across them.

## Slide 11 — Self-healing
- K8s watches pod health. A pod dies → K8s starts a replacement. No human needed.

## Slide 12 — Rolling updates
- Deploy a new version **gradually** — old pods replaced by new, a few at a time.
- **Zero downtime**; roll back if something's wrong.

## Slide 13 — How CI/CD connects
```
Pipeline builds the image → Kubernetes pulls it → runs it in production
```
**Speaker note:** The full chain is now visible: Git → pipeline → image → K8s.

---

# PART D — Live Demo (15 min)

## Slide 14 — Watch it happen
> **Switch to the terminal. Full script: `labs/kubernetes/DEMO-SCRIPT.md`**
1. `kubectl apply -f deployment.yaml` → app running.
2. `kubectl scale deployment hello-devops --replicas=3` → watch pods appear.
3. `kubectl delete pod <name>` → watch K8s restart it (self-healing).
4. `kubectl get pods` before/after.

**Speaker note:** The demo is critical — abstract K8s is hard to retain; seeing it heal a killed pod is the moment it clicks.

## Slide 15 — Out of scope today
- Helm, Ingress, Namespaces, RBAC, Persistent Volumes.
- "These exist and matter — but they're for another day. Today: the core loop."

## Slide 16 — Bridge to Monitoring
> K8s keeps our app running and healthy.
> **But how do we actually *know* it's healthy? → Monitoring.**

**Speaker note:** Closing line: "The image you built this morning is now running, scaled, and self-healing in a cluster. Last question of the day: how do we know it's OK? That's the feedback loop."
