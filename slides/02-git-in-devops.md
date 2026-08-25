# Session 2 — Git's Role in DevOps

**9:30 – 9:50 (20 min)** · Interactive recall + diagram · **Goal:** connect existing Git knowledge to the pipeline. **This is a connector, NOT a Git lesson. Strictly 20 minutes.**

---

## Slide 1 — Title
**Git's Role in DevOps**
*You already know Git. Today we plug it into the machine.*

**Speaker note:** Open with a question, not a slide: **"Who remembers what a pull request does?"** Take 2–3 answers. Build from their words. This whole session is a bridge from what they learned Aug 12.

---

## Slide 2 — Git is the single source of truth
- Every automation in DevOps starts from **one place: the Git repository.**
- Code, pipeline definitions (`ci.yml`), even infrastructure — all live in Git.
- If it's not in Git, it doesn't exist as far as automation is concerned.

**Speaker note:** Stress: the pipeline we build later reads its instructions *from the repo itself* (`.github/workflows/`). The repo drives everything.

---

## Slide 3 — A push/merge triggers the pipeline
```
Developer pushes code  ─►  Git repository  ─►  CI/CD pipeline starts automatically
      (or merges a PR)                            (build → test → deploy)
```
- The moment code lands on a branch, automation wakes up.
- No human clicks "go." The event *is* the trigger.

**Speaker note:** This is THE connection to the next session. "Remember this arrow — in 30 minutes you'll watch it happen live on real GitHub."

---

## Slide 4 — Feature branch workflow (in a DevOps context)
```
main ────●────────────●─────────►   (always deployable)
          \          /
feature    ●──●──●──●   ← work happens here, PR merges back
```
- Work on a **branch**, open a **pull request**, pipeline validates it, then merge to `main`.
- `main` stays green and deployable at all times.

**Speaker note:** Tie to their Git training: "The branching you learned isn't just tidy — it's what lets automation safely test changes *before* they reach production."

---

## Slide 5 — A peek at GitOps
- **GitOps:** manage deployments *entirely through Git*.
- Want to change what's running in production? You change a file in Git; automation makes reality match it.
- Git becomes the control panel for the whole system.

**Speaker note:** One sentence only — awareness, not depth. "Just know the term exists; it takes the 'Git is the source of truth' idea all the way to deployment."

---

## Slide 6 — Bridge to CI/CD
> Git holds the code and fires the trigger.
> **Next: what actually happens when that trigger fires?**

**Speaker note:** Hard stop at 20 minutes. Transition straight into CI/CD. Don't get pulled into Git command questions — park them for the break.
