# Quiz — Answer Key

| Q | Answer | Why |
|---|--------|-----|
| 1 | **B** | DevOps is culture and practices first; tools support it. |
| 2 | **B** | A merge/push is the event that triggers the CI/CD pipeline. |
| 3 | **B** | CI = every change is automatically built and tested, integrated often. |
| 4 | **B** | Delivery keeps a manual approval gate before production; Deployment releases automatically. |
| 5 | **B** | `on:` defines the trigger — the events that start the workflow. |
| 6 | **A** | Containers package the app + its environment so it runs the same everywhere. |
| 7 | **C** | Containers share the host OS kernel → lightweight, fast to start. VMs each carry a full OS. |
| 8 | **C** | The Pod is the smallest deployable unit in Kubernetes. |
| 9 | **C** | K8s reconciles actual state to desired state (3) → starts a replacement pod. Self-healing. |
| 10 | **B** | The three pillars of observability are Metrics, Logs, and Traces. |

**Bonus model answer:**
> "Code lives in **Git**; when we push, **GitHub Actions** automatically builds and tests it and packages it into a **Docker** image; **Kubernetes** runs that image in production, scaling and healing it; and **Monitoring** tells us it's healthy — feeding back into the next improvement."

**Scoring guide (optional):** 8–10 = strong grasp · 5–7 = solid, review the misses · <5 = revisit the lifecycle diagram together.
