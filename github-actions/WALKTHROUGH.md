# GitHub Actions — Line-by-Line Walkthrough

Use this during the **CI/CD + GitHub Actions** session (9:50–11:00). The goal is that scholars can **read** a pipeline file and understand what it does — not write one from scratch.

The file lives at `.github/workflows/ci.yml`. GitHub automatically finds and runs any workflow in the `.github/workflows/` folder.

---

## The mental model first

Say this before showing YAML:

> "A workflow is a set of instructions that GitHub runs **for you** on a fresh computer in the cloud, every time something happens to your code. Let's read one."

Map to the pipeline stages from the previous section:

```
Trigger → Build → Test → Docker build
  on:      npm      npm      docker
          install   test     build
```

---

## Reading it line by line

```yaml
name: CI Pipeline
```
The display name you see in the **Actions** tab. Cosmetic only.

```yaml
on: [push, pull_request]
```
**The trigger.** "Run this whenever code is pushed, or a pull request is opened." This is the bridge from the Git session: *a merge/PR automatically triggers the pipeline.*

```yaml
jobs:
  node-build-and-test:
    runs-on: ubuntu-latest
```
A **job** is a group of steps that run together. `runs-on` picks the **runner** — a fresh virtual machine GitHub spins up. Here, a clean Ubuntu box. Nothing from your laptop; it starts empty every time.

```yaml
    steps:
      - name: Check out code
        uses: actions/checkout@v4
```
A **step** does one thing. `uses:` pulls in a pre-built **action** others wrote. `checkout` copies your repo onto the empty runner — without this, the runner has no code.

```yaml
      - name: Set up Node.js
        uses: actions/setup-node@v4
        with:
          node-version: "20"
```
Installs Node 20 on the runner. `with:` passes settings to the action.

```yaml
      - name: Install dependencies
        run: npm install
```
`run:` executes a shell command — exactly what you'd type in a terminal. This is the **resolve dependencies** stage.

```yaml
      - name: Run tests
        run: npm test
```
The **test** stage. If tests fail, this step exits non-zero, the job goes **red**, and the pipeline stops. This is CI catching bugs before they merge.

```yaml
      - name: Build artifact
        run: npm run build
```
The **build** stage — produce the thing you'd ship.

```yaml
  docker-build:
    needs: [node-build-and-test, python-build-and-test]
```
A second job that only runs **after** the test jobs pass (`needs:`). It builds the Docker image — showing how **CI connects to Docker**: the pipeline builds the image that Kubernetes will later run.

---

## The live demo (this is the memorable part)

1. Open the repo's **Actions** tab on screen — show a previous green run.
2. Make a trivial change (edit the greeting string in `app.js` or `app.py`), commit, and push — or have a scholar push.
3. **Refresh the Actions tab.** A new run appears, yellow (running) → green (passed). Click in, expand the steps, show the live logs.
4. **Break it on purpose:** change the expected string in the test so it fails, push, and watch the run go **red**. Click the failed step — the error is right there.
5. Fix it, push, green again.

> Takeaway line: *"You didn't run anything on your machine. GitHub did it all, automatically, the moment you pushed. That's continuous integration."*

---

## Where SAP Piper fits (awareness, ~2 min)

- **Piper** is SAP's open-source library of **reusable pipeline steps** (build, test, scan, deploy) for common SAP tech stacks.
- Instead of writing every step by hand, teams call ready-made Piper steps from their GitHub Actions or Jenkins pipeline.
- Analogy: *"The `uses: actions/checkout` we just saw is a reusable step someone else wrote. Piper is a whole library of those, tuned for SAP projects."*
- No live demo — just show a one-line example of calling a Piper step and move on.
