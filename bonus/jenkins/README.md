# Jenkins Bonus Example

**This is optional reference material.** The live CI/CD hands-on uses GitHub Actions. Show this only if there's interest or spare time — the point is to reinforce that pipeline *concepts* are tool-independent.

## The one-slide message

> "GitHub Actions isn't the only CI/CD tool. Jenkins is the classic, self-hosted one. Look — **same stages** (build, test, deploy), just different syntax. Once you understand the concepts, switching tools is easy."

Put the two files side by side on screen:

| Concept | GitHub Actions (`ci.yml`) | Jenkins (`Jenkinsfile`) |
|---------|---------------------------|--------------------------|
| Trigger | `on: [push, pull_request]` | SCM polling / webhook (configured in Jenkins UI) |
| Where it runs | `runs-on: ubuntu-latest` | `agent any` |
| A phase | `job` | `stage` |
| A command | `run: npm test` | `sh 'npm test'` |
| Hosting | GitHub-hosted, zero setup | You run the Jenkins server yourself |

## If you want to actually run it (trainer only, pre-session)

Fastest way is the official Docker image:

```bash
docker run -d --name jenkins -p 8080:8080 -p 50000:50000 \
  -v jenkins_home:/var/jenkins_home \
  jenkins/jenkins:lts

# Get the initial admin password:
docker exec jenkins cat /var/jenkins_home/secrets/initialAdminPassword
```

Then open http://localhost:8080, complete setup, create a **Pipeline** job, and point it at a repo containing this `Jenkinsfile` (or paste the script directly into the job's "Pipeline script" box).

> Note: the `Docker Build` stage needs Docker available to the Jenkins agent. For a simple classroom demo, you can delete that stage and keep only Build + Test.

## Recommendation

Don't spend live time standing up Jenkins on the day. A screenshot of a green Jenkins pipeline next to the green GitHub Actions run makes the point in 60 seconds.
