# Kubernetes Live Demo — Trainer Script

**Runs on YOUR MacBook, projected.** Scholars watch. Time budget: ~15 min (session Part D).

This demo proves the three things you just explained: **desired state, scaling, self-healing.**

---

## One-time setup (do this the night before — see PREREQUISITES.md)

You need a local cluster. Easiest on macOS: **Docker Desktop → Settings → Kubernetes → Enable Kubernetes.**

Verify:
```bash
kubectl cluster-info
kubectl get nodes          # should show 1 node, STATUS Ready
```

Build the demo image locally so the cluster can use it without a registry:
```bash
docker build -t training-node-app:demo labs/docker/node-app
```

> With Docker Desktop's Kubernetes, locally-built images are available to the cluster and the manifest uses `imagePullPolicy: Never`. If you use **kind** instead, load it with:
> `kind load docker-image training-node-app:demo`

Pre-pull nothing else — keep it offline-safe.

---

## The demo (live, ~15 min)

### 1. Show there's nothing running (30s)
```bash
kubectl get pods
```
> "Empty. Let's tell Kubernetes what we want."

### 2. Apply the desired state (2 min)
```bash
kubectl apply -f labs/kubernetes/deployment.yaml
kubectl apply -f labs/kubernetes/service.yaml
kubectl get pods
```
> "I didn't say *how* to start it — I declared *what I want* in a file. Kubernetes made it happen."

Show it responding:
```bash
curl localhost:30080
```

### 3. Scale up — show pods appear (3 min)
```bash
kubectl scale deployment hello-devops --replicas=3
kubectl get pods
```
Run `kubectl get pods` a couple times — watch it go from 1 to 3.
> "One command. Three copies, load-balanced behind one Service. Imagine doing that by hand under traffic."

### 4. Self-healing — delete a pod, watch it come back (4 min)
Open a watch in one window:
```bash
kubectl get pods -w
```
In another, delete one pod (copy a real name from the list):
```bash
kubectl delete pod <paste-a-pod-name>
```
> "I just killed a running app. Watch — Kubernetes noticed the gap between desired (3) and actual (2), and is already starting a replacement. Nobody got paged."

Back to 3 pods automatically. Stop the watch with `Ctrl+C`.

### 5. (Optional) Rolling update mention (1 min)
> "If I change the image version and re-apply, Kubernetes replaces pods gradually — zero downtime. That's a rolling update."

### 6. Tear down (30s)
```bash
kubectl delete -f labs/kubernetes/service.yaml
kubectl delete -f labs/kubernetes/deployment.yaml
```

---

## Expected output cheat-sheet

| Command | You should see |
|---------|----------------|
| `kubectl get nodes` | 1 node, `Ready` |
| `kubectl apply -f deployment.yaml` | `deployment.apps/hello-devops created` |
| `kubectl get pods` (after scale) | 3 pods, `Running` |
| `curl localhost:30080` | `Hello from DevOps Training! (Node.js) — host: hello-devops-...` |
| after `kubectl delete pod` | a new pod appears `ContainerCreating` → `Running` |

---

## Fallbacks (if the cluster misbehaves)

1. **Pods stuck `ErrImageNeverPull` / `ImagePullBackOff`** → the image isn't in the cluster. Re-run the `docker build ... :demo` step; for kind, re-run `kind load docker-image`.
2. **Docker Desktop K8s won't start** → quit Docker Desktop, reopen, wait for both whale + K8s to go green. Or fall back to `minikube start`.
3. **Everything is down and time is short** → use the browser scenario at **https://killercoda.com/playgrounds/scenario/kubernetes** and run the same commands there; or walk through pre-captured output (screenshots in `trainer/` if you grab them beforehand).

---

## The closing line (say this)

> "Remember the image you built in the Docker lab this morning? *This* — Kubernetes — is what runs it in production, keeps 3 copies alive, scales it, and heals it when it breaks. That's the whole point of orchestration."
