# Session 1 — What is DevOps?

**9:00 – 9:30 (30 min)** · Concept + discussion · **Goal:** set the culture and mindset before touching any tool.

---

## Slide 1 — Title
**What is DevOps?**
SAP Scholar Program · DevOps Track
*Culture first, tools second.*

**Speaker note:** Open warm. "By 4:30 today, every one of you will be able to tell one story — from a line of code to a running, monitored app in production. Let's start with *why* DevOps exists at all."

---

## Slide 2 — The problem: Dev vs Ops silos
- **Developers** want to ship new features fast — change.
- **Operations** want the system stable — no change.
- These goals fight each other. Result: slow releases, finger-pointing, "it worked on my machine."

**Speaker note — analogy:** A restaurant where chefs (Dev) and waiters (Ops) don't talk. Chefs cook whatever, whenever; waiters have no idea what's coming. Food gets cold, orders get lost, customers wait. DevOps = one team, one flow, from kitchen to table.

---

## Slide 3 — Traditional SDLC vs DevOps
| Traditional | DevOps |
|-------------|--------|
| Dev throws code "over the wall" to Ops | Dev + Ops share ownership |
| Big, rare, risky releases | Small, frequent, safe releases |
| Manual steps, human error | Automated, repeatable |
| Blame when it breaks | Shared responsibility, fast fix |

**Speaker note:** Ask the room: "Who has heard 'it works on my machine'?" Hands go up. "That sentence is the entire reason DevOps exists."

---

## Slide 4 — DevOps is culture first
- **Collaboration** — Dev and Ops share goals and tools.
- **Automation** — if you do it twice, script it.
- **Fast feedback** — find problems in minutes, not weeks.
- **Continuous improvement** — every cycle gets a little better.

**Speaker note:** Emphasise: the tools we'll learn today (GitHub Actions, Docker, K8s) are just *how* we express this culture. Tools without the mindset don't help.

---

## Slide 5 — The DevOps lifecycle (the infinity loop)
```
        Plan → Code → Build → Test
          ↑                      ↓
      Monitor ← Operate ← Deploy ← Release
```
It's a **loop**, not a line — it never stops. Monitoring feeds back into planning.

**Speaker note:** DRAW THIS LIVE as an infinity (∞) loop. Left side = Dev, right side = Ops, they meet in the middle. Tell them: "We'll fill in a tool at each stage as the day goes on. By tonight this whole loop will be full."

---

## Slide 6 — How DevOps shows up at SAP
- **SAP BTP** (Business Technology Platform) — where cloud apps run.
- **SAP CI/CD Service** — managed pipelines.
- **Cloud-native workloads** — containers and Kubernetes at scale.
- **SAP Piper** — reusable pipeline building blocks (more later).

**Speaker note:** Keep light — plant the seed that this isn't academic; it's how SAP ships software.

---

## Slide 7 — Today's journey (preview)
```
Code → Git → CI/CD → Docker → Cloud/BTP → Kubernetes → Monitoring
```
Every session builds on the last. Keep this line in your head all day.

**Speaker note:** End the opener with energy. "Hold onto that one line. Every session today is one arrow in it. Let's go."
