# Session 7 — Monitoring & Observability

**3:15 – 3:55 (40 min)** · Concept + dashboard demo · **Goal:** close the DevOps feedback loop — how teams know their system is healthy.

---

## Slide 1 — Title
**Monitoring & Observability**
*Closing the loop.*

**Speaker note:** "We've deployed and it's self-healing. But how do we *know* it's actually working? This is the last arrow in our infinity loop."

---

## Slide 2 — Why monitoring matters
- **You can't improve what you can't measure.**
- Problems need **fast detection** — before users notice, ideally.
- Monitoring turns "I think it's fine" into "I know it's fine."

**Speaker note:** Ask: "How would you know right now if your deployed app was down?" If they hesitate — that's the point.

---

## Slide 3 — The three pillars of observability
```
   METRICS          LOGS             TRACES
  (numbers)     (event records)   (request journeys)
   CPU 40%      "user logged in"   req → svc A → svc B → svc C
   errors/sec   "error at 10:32"   (where did the time go?)
```

**Speaker note:** Analogy set (use it):
- **Metrics** = your car's **dashboard** (speed, fuel, temperature — numbers over time).
- **Logs** = the **black box recorder** (exactly what happened and when).
- **Traces** = **GPS trip history** (the full path a single request took).

---

## Slide 4 — Metrics
- Numerical measurements over time: **CPU, memory, error rate, latency, request rate.**
- Great for dashboards and trends. "Is error rate climbing?"

## Slide 5 — Logs
- Timestamped event records — **what happened and when.**
- First thing you read when something breaks.

## Slide 6 — Traces
- Follow **one request** across multiple services, end to end.
- Essential in microservices: "Which service made this request slow?"

---

## Slide 7 — Alerting
- Set **thresholds** (e.g. error rate > 5%).
- Breach → **alert** fires → notifies the **on-call** engineer.
- The system tells *you* something's wrong — you don't sit watching screens.

**Speaker note:** "Good monitoring means you find out from your tools, not from angry users on Twitter."

---

## Slide 8 — The tools (awareness only — no setup)
- **Prometheus** — collects metrics.
- **Grafana** — visualises them in dashboards.
- **ELK Stack** (Elasticsearch, Logstash, Kibana) — logs.

**Speaker note:** Show a real/realistic **Grafana dashboard** on screen here. Just point at panels: "each of these is a metric over time." Don't set anything up.

---

## Slide 9 — SLI / SLO / SLA
- **SLI** — *Indicator*: what you measure (e.g. % of requests under 200ms).
- **SLO** — *Objective*: your internal target (e.g. 99.9% of requests under 200ms).
- **SLA** — *Agreement*: the promise to customers (often with penalties).

**Speaker note:** One line: "SLI = the number, SLO = the goal, SLA = the promise. This is what 'healthy' means in measurable terms."

---

## Slide 10 — Closing the loop
```
Monitor → feedback → Plan the next improvement → Code → Build → ... → Monitor
```
Monitoring data feeds straight back into **planning** the next change. The loop never ends.

**Speaker note:** DRAW the full infinity loop again and put monitoring at the feedback point — this visually closes the entire day. "We're back where we started this morning — but now the loop is complete."
