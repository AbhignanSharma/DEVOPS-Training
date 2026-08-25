# Session 4 — Containerization with Docker

**11:15 – 12:00 (45 min)** · Visual walkthrough + Dockerfile preview · **Goal:** explain what containers are and how Docker works. **Concepts only — hands-on is after lunch. Don't run anything yet.**

---

## Slide 1 — Title
**Containerization with Docker**
*Solving "it works on my machine," for real.*

**Speaker note:** Callback: "The pipeline just built a Docker image. Let's understand what that actually is."

---

## Slide 2 — The "it works on my machine" problem
- Your laptop has Node 20, a certain OS, certain libraries. The server has different ones.
- Code that runs for you crashes in production — different environment.
- In a team, everyone's machine is slightly different. Chaos.

**Speaker note:** Ask: "Has anyone had code work for them but not for a teammate?" Let it land — this is the pain containers fix.

---

## Slide 3 — What is a container?
- A **container** packages your app **+ everything it needs to run** (runtime, libraries, config) into one isolated, portable unit.
- It runs **the same way everywhere** — your laptop, a colleague's, the cloud.
- "Build once, run anywhere."

**Speaker note:** Analogy: a shipping container. Doesn't matter what's inside or which ship/truck/port — the container is standard, so it just works everywhere.

---

## Slide 4 — VMs vs Containers
```
   VIRTUAL MACHINES              CONTAINERS
 ┌──────┐ ┌──────┐          ┌──────┐ ┌──────┐
 │ App  │ │ App  │          │ App  │ │ App  │
 │ Libs │ │ Libs │          │ Libs │ │ Libs │
 │Guest │ │Guest │          └──────┘ └──────┘
 │  OS  │ │  OS  │          ┌────────────────┐
 └──────┘ └──────┘          │  Docker Engine │
 ┌────────────────┐         ├────────────────┤
 │   Hypervisor   │         │   Host OS      │
 ├────────────────┤         ├────────────────┤
 │    Host OS     │         │    Hardware    │
 └────────────────┘         └────────────────┘
```
| | VM | Container |
|-|----|-----------|
| Contains | Full guest OS | Just app + libs |
| Size | Gigabytes | Megabytes |
| Startup | Minutes | Seconds |
| OS | Each has its own | Share the host's |

**Speaker note:** Key point: containers **share the host OS kernel**, so they're light and fast. VMs each haul a full OS. That's why you can run dozens of containers where you'd run a few VMs.

---

## Slide 5 — Docker architecture
- **Docker Engine** — the runtime that builds and runs containers.
- **Image** — a read-only template (your app packaged up).
- **Container** — a running instance of an image.
- **Dockerfile** — the recipe that builds an image.
- **Registry** — where images are stored/shared (Docker Hub, SAP internal registry).

**Speaker note:** Relationship line: *"Dockerfile → (build) → Image → (run) → Container. Registry is where images live in between."*

---

## Slide 6 — What's a Dockerfile?
```dockerfile
FROM node:20-alpine       # start from a base image
WORKDIR /app              # set working dir
COPY package.json ./      # copy deps manifest
RUN npm install           # install dependencies
COPY . .                  # copy the app code
EXPOSE 8080               # document the port
CMD ["npm", "start"]      # how to start it
```

**Speaker note:** Walk each line — but **do NOT run it**. "You'll build this exact thing yourselves after lunch." This is the same Dockerfile in `labs/docker/node-app/`.

---

## Slide 7 — Registries
- After building, you **push** an image to a registry.
- Others (and pipelines, and Kubernetes) **pull** it from there.
- **Docker Hub** — public. **SAP internal registry** — for SAP work.

---

## Slide 8 — How Docker connects to CI/CD
```
Pipeline builds the image → pushes to registry → deployment pulls & runs it
```
**Speaker note:** Close by connecting back to the CI/CD diagram: "The `docker build` step in our pipeline this morning? It produces one of these images. And after lunch, *you'll* build one by hand — then later, Kubernetes will run it."
