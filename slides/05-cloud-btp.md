# Session 5 — Cloud & Infrastructure Basics

**1:15 – 1:45 (30 min)** · Concept session · **Goal:** enough cloud context to understand where Kubernetes runs. **Keep it tight — scholars have CNDJ cloud context already. Don't repeat, just set up "where does K8s run?"**

---

## Slide 1 — Title
**Cloud & Infrastructure Basics**
*Where does all this actually run?*

**Speaker note:** Post-lunch, low-energy slot — keep it brisk and interactive. "You just containerized an app. Where do those containers actually live? Let's talk infrastructure."

---

## Slide 2 — What is cloud computing?
- **On-demand** computing resources over the internet.
- **Pay-as-you-go** — rent instead of buy; scale up and down.
- No buying/racking physical servers.

**Speaker note:** One line, since CNDJ covered this: "Instead of owning a data centre, you rent exactly what you need, when you need it."

---

## Slide 3 — IaaS / PaaS / SaaS (the pizza analogy)
```
             You manage ▓   Provider manages ░

On-prem   ▓▓▓▓▓▓▓▓  (make pizza at home — everything yourself)
IaaS      ░░▓▓▓▓▓▓  (take-and-bake — they supply, you cook)
PaaS      ░░░░░▓▓▓  (delivery — you just provide the table)
SaaS      ░░░░░░░░  (dine out — you just eat)
```
- **IaaS** — you get VMs/storage/network; you manage the OS up. (e.g. raw cloud VMs)
- **PaaS** — you deploy code; the platform handles the rest. (**SAP BTP**)
- **SaaS** — you just use the finished app. (e.g. SuccessFactors, Concur)

**Speaker note:** The pizza analogy always lands — walk it once. The point: you choose how much you manage vs hand off.

---

## Slide 4 — Key cloud resources
- **Compute** — VMs, containers.
- **Storage** — object stores, disks.
- **Networking** — load balancers, virtual networks.
- **Managed databases** — the provider runs the DB for you.

**Speaker note:** Keep to 30 seconds — name them so the K8s terms later aren't foreign.

---

## Slide 5 — Regions & Availability Zones
- **Region** — a geographic location (e.g. Europe, US).
- **Availability Zone** — isolated data centres within a region.
- Spread across zones → if one fails, your app stays up. **Redundancy & resilience.**

**Speaker note:** Tie to reliability: "This is *why* we run multiple copies of an app — and Kubernetes, next session, is what manages those copies."

---

## Slide 6 — SAP BTP
- **SAP Business Technology Platform** — the PaaS scholars will actually work on.
- Build, run, and extend SAP applications in the cloud.
- Provides the compute, services, and runtime your containers need.

---

## Slide 7 — The set-up question
> Cloud gives us the machines.
> Containers package our apps.
> **But who manages hundreds of containers across all those machines?**
> → **Kubernetes. That's next.**

**Speaker note:** This slide is the entire job of the session. Land the question and move on — don't overrun.
