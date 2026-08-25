# DevOps Training — Quiz

10 questions covering the day. Multiple choice, one correct answer each. Use as a handout or run it verbally in the recap. Answers in `ANSWER-KEY.md`.

---

**1. DevOps is best described as:**
- A) A single software tool you install
- B) A culture and set of practices, supported by tools
- C) A programming language
- D) A type of cloud server

**2. In a DevOps workflow, what usually happens automatically when code is merged to `main`?**
- A) Nothing — someone must start everything by hand
- B) A CI/CD pipeline is triggered
- C) The code is deleted
- D) The repository becomes private

**3. What does Continuous Integration (CI) mean?**
- A) The app runs continuously without stopping
- B) Every code change is automatically built and tested
- C) Developers integrate once a year
- D) The internet connection stays on

**4. The difference between Continuous Delivery and Continuous Deployment is:**
- A) There is no difference
- B) Delivery needs a manual approval to release; Deployment releases automatically
- C) Deployment is slower than Delivery
- D) Delivery doesn't run tests

**5. In a GitHub Actions workflow file, what does `on: [push, pull_request]` define?**
- A) The programming language
- B) The trigger — when the workflow runs
- C) The name shown in the Actions tab
- D) The machine the job runs on

**6. A Docker container primarily solves which problem?**
- A) "It works on my machine" — inconsistent environments
- B) Slow internet
- C) Forgetting your password
- D) Writing shorter code

**7. Which statement about VMs vs containers is correct?**
- A) Containers each include a full guest operating system
- B) Containers are heavier and slower to start than VMs
- C) Containers share the host OS kernel and are lightweight
- D) VMs and containers are exactly the same

**8. In Kubernetes, what is the smallest deployable unit?**
- A) A Node
- B) A Cluster
- C) A Pod
- D) A Service

**9. If you set a Deployment to `replicas: 3` and manually delete one pod, Kubernetes will:**
- A) Do nothing
- B) Delete the other two as well
- C) Automatically start a new pod to get back to 3 (self-healing)
- D) Shut down the cluster

**10. Which are the three pillars of observability?**
- A) Build, Test, Deploy
- B) Metrics, Logs, Traces
- C) CPU, RAM, Disk
- D) Plan, Code, Operate

---

*Bonus (verbal): In one sentence, tell the story of today using these words — Git, GitHub Actions, Docker, Kubernetes, Monitoring.*
