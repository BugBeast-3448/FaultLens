# FaultLens

**Making Production Failures Explainable.**

> **Status:** Initial Planning & Architecture Design — *Features listed below describe the proposed scope.*

FaultLens is an intelligent observability and root cause analysis platform for distributed software systems. Instead of only alerting that something failed, it correlates logs, metrics, and distributed traces with service dependencies to explain **what** happened, **where** it happened, **why** it probably happened, and **what** to investigate next.

---

## Why FaultLens?

In microservice architectures, a single underlying issue (such as database connection pool exhaustion) can trigger cascading timeouts, error logs, and alerts across multiple services. Traditional monitoring flags symptoms across fragmented tools, leaving engineers to manually piece together the root cause.

FaultLens bridges this gap with an evidence-based investigation pipeline:

1. **Collect & Process** — Ingest and normalize logs, metrics, traces, and deployment/infrastructure events.
2. **Detect & Correlate** — Flag anomalies and link related events across services using timestamps and dependencies.
3. **Rank Root Causes** — Score probable causes using supporting evidence rather than guesswork.
4. **Explain & Recommend** — Use AI to summarize the evidence-backed diagnosis and suggest next steps.

---

## Core Features

- **Telemetry Monitoring:** Unified ingestion of logs, metrics, distributed traces, and deployment/infrastructure events.
- **Anomaly Detection:** Detect latency spikes, error surges, resource saturation, and traffic anomalies (rule-based/statistical initially, evolving to ML).
- **Log & Trace Analysis:** Parse and classify log errors; trace slow or failed requests across service boundaries and database queries.
- **Service Dependency Mapping & Event Correlation:** Model service-to-infrastructure relationships to connect cascading failures over time.
- **Root Cause Analysis Engine:** Rank candidate causes with confidence levels, supporting evidence, and affected components.
- **AI-Assisted Explanations & Incident Reports:** Generate readable, evidence-grounded incident summaries and recommended actions.

---

## High-Level Architecture

```text
Monitored Application (Logs, Metrics, Traces)
                  │
                  ▼
     OpenTelemetry Collection
                  │
                  ▼
   Ingestion & Processing Layer
                  │
                  ▼
Analysis Engine (Logs | Anomalies | Traces)
                  │
                  ▼
 Correlation & Root Cause Ranking
                  │
                  ▼
    AI Explanation (Evidence-Based)
                  │
                  ▼
     Backend API ──► Web Dashboard
```

---

## Proposed Tech Stack

| Layer | Technologies |
|---|---|
| **Backend & API** | Python, Django REST Framework |
| **Frontend** | React.js |
| **Database** | PostgreSQL |
| **Data & ML** | Pandas, NumPy, Scikit-learn |
| **Observability** | OpenTelemetry, Prometheus, Grafana, Grafana Loki |
| **Infrastructure & AI** | Docker, LLM API |

---

## Roadmap

1. **Foundation & Telemetry:** Project setup, Docker environment, simulated microservices, and OpenTelemetry pipeline.
2. **Monitoring & Anomaly Detection:** Dashboard, Prometheus/Grafana/Loki integration, and initial anomaly detection.
3. **Event Correlation:** Cross-telemetry correlation and service dependency mapping.
4. **Root Cause Engine:** Evidence-based cause ranking and failure-propagation analysis.
5. **AI Investigation & Reporting:** Evidence-grounded incident explanations and structured reports.
6. **Evaluation & Optimization:** Fault-injection testing (e.g., DB pool exhaustion, CPU/memory spikes, network latency) measured by detection precision/recall, Top-1/Top-3 RCA accuracy, false-positive rate, and time to diagnosis.
