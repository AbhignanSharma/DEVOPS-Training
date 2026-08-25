# Docker Hands-On Lab — Scholar Guide

**Time:** 30 minutes · **Goal:** write, build, and run a real Docker container.

You can use **either** the Node.js **or** the Python app — they do exactly the same thing. Pick the language you're most comfortable with.

> Everything you need is already in this repo. You do **not** need to install Node or Python — Docker handles that inside the container.

---

## Before you start (2 min)

Check Docker is running:

```bash
docker --version
docker info
```

If `docker info` prints a big block of text with no error, you're good. If it errors, open **Docker Desktop** and wait for the whale icon to go steady.

---

## Step 1 — Look at the Dockerfile (3 min)

Open the `Dockerfile` in your chosen app folder:

- Node.js: `labs/docker/node-app/Dockerfile`
- Python: `labs/docker/python-app/Dockerfile`

Read the comments top to bottom. This file is the **recipe** that builds your image. Notice the pattern: pick a base image → copy code in → install deps → say how to start it.

---

## Step 2 — Build the image (5 min)

Move into your app folder and build. The `-t` flag **t**ags (names) the image; the `.` means "use the Dockerfile in this directory."

**Node.js:**
```bash
cd labs/docker/node-app
docker build -t my-app .
```

**Python:**
```bash
cd labs/docker/python-app
docker build -t my-app .
```

Watch the output — each line in the Dockerfile becomes a build **step**. The first build downloads the base image, so it takes a moment; later builds are cached and faster.

Confirm your image exists:
```bash
docker images | grep my-app
```

---

## Step 3 — Run the container (5 min)

```bash
docker run -d -p 8080:8080 --name my-running-app my-app
```

- `-d` runs it in the background (detached)
- `-p 8080:8080` maps **your machine's** port 8080 → the **container's** port 8080
- `--name` gives the running container a friendly name

Check it's running:
```bash
docker ps
```

---

## Step 4 — Open the app (3 min)

In a browser go to **http://localhost:8080**, or from the terminal:

```bash
curl localhost:8080
curl localhost:8080/health
```

You should see a "Hello from DevOps Training!" message. 🎉 That message is coming from **inside your container**.

---

## Step 5 — Stop and clean up (3 min)

```bash
docker stop my-running-app
docker rm my-running-app
```

See the logs of what happened while it ran (optional):
```bash
docker logs my-running-app   # run BEFORE `docker rm`
```

---

## Stretch goal — push to a registry (if time)

A registry is where images live so other machines (and Kubernetes) can pull them.

```bash
# Log in (Docker Hub account needed)
docker login

# Tag the image with your Docker Hub username
docker tag my-app YOUR_USERNAME/my-app:1.0

# Push it
docker push YOUR_USERNAME/my-app:1.0
```

---

## If something breaks

| Symptom | Fix |
|---------|-----|
| `Cannot connect to the Docker daemon` | Open Docker Desktop, wait for it to start, retry. |
| `port is already allocated` | Use a different host port: `-p 8081:8080`, then open `localhost:8081`. |
| Build hangs on first step | Slow network downloading the base image — wait, or ask a neighbour to share. |
| Totally stuck for 5 min | Pair up with someone whose setup works, or use **Play with Docker**: https://labs.play-with-docker.com |

---

## What you just did (connect it back)

```
You wrote a Dockerfile  →  built an image  →  ran it as a container.
This is EXACTLY what a CI/CD pipeline does automatically,
and the image you built is EXACTLY what Kubernetes runs in production.
```
