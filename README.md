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

FaultLens is organized into **five primary layers**:

1. **Monitored Application Layer** — Minimal 3-service Django REST Framework e-commerce backend (`Order Service :8001`, `Product Service :8002`, `Payment Service :8003`, each owning its own PostgreSQL 18 database: `order_db`, `product_db`, `payment_db`) running locally without Docker/K8s required. *(Google Online Boutique & OTel Astronomy Shop remain future validation targets.)*
2. **Telemetry Collection Layer** — `OpenTelemetry SDK` and `OpenTelemetry Collector` processing pipeline.
3. **Telemetry Storage & Processing Layer** — `Prometheus` (metrics), `Grafana Loki` (logs), `Grafana Tempo` (traces), and `Grafana` visualization.
4. **Intelligence & RCA Layer** — Telemetry Retrieval → Processing → Anomaly Detection → Event Correlation → Dependency Analysis → Root Cause Analysis → Evidence Ranking → AI Explanation.
5. **Application & Presentation Layer** — `Django REST Framework` + `PostgreSQL` → `React.js` Dashboard (System Health, Incidents, RCA, Evidence, Reports).

```text
+-------------------------------------------------------------------+
| 1. MONITORED APPLICATION LAYER                                    |
|    Order (:8001) ─► Product (:8002) & Payment (:8003) ─► Postgres |
|                    (Logs, Metrics, Traces)                        |
+---------------------------------+---------------------------------+
                                  │
                                  ▼
+-------------------------------------------------------------------+
| 2. TELEMETRY COLLECTION LAYER                                     |
|    OpenTelemetry SDK ──► OpenTelemetry Collector Pipeline         |
+---------------------------------+---------------------------------+
                                  │
                                  ▼
+-------------------------------------------------------------------+
| 3. TELEMETRY STORAGE & PROCESSING LAYER                           |
|    Prometheus (Metrics) | Loki (Logs) | Tempo (Traces) | Grafana  |
+---------------------------------+---------------------------------+
                                  │
                                  ▼
+-------------------------------------------------------------------+
| 4. INTELLIGENCE & RCA LAYER                                       |
|    Retrieval ─► Processing ─► Anomaly Detection ─► Correlation    |
|    ─► Dependency Analysis ─► RCA ─► Evidence Ranking ─► AI Explain|
+---------------------------------+---------------------------------+
                                  │
                                  ▼
+-------------------------------------------------------------------+
| 5. APPLICATION & PRESENTATION LAYER                               |
|    Django REST Framework ─► PostgreSQL ─► React.js Dashboard      |
+-------------------------------------------------------------------+
```

---

## Proposed Tech Stack

| Category | Technology | Purpose |
|---|---|---|
| **Language** | Python | Core application logic, telemetry analysis, and RCA engine |
| **Backend** | Django REST Framework | REST APIs, incident management, and service coordination |
| **Frontend** | React.js | Interactive dashboard, dependency graphs, and incident views |
| **Database** | PostgreSQL | Users, services, incidents, and investigation results |
| **Data & ML** | Pandas, NumPy, Scikit-learn | Telemetry processing, statistical analysis, and anomaly detection |
| **Observability** | OpenTelemetry, Prometheus, Grafana Loki, Grafana Tempo, Grafana | Telemetry collection, metrics/logs/traces storage, and visualization |
| **Infrastructure** | Docker | Containerized microservices and consistent dev environments |
| **AI Integration** | LLM API | Evidence-grounded incident explanations and recommendations |

---

## Roadmap

1. **Monitored Application Setup:** Build the minimal 3-service Python e-commerce backend (`Order`, `Product`, `Payment` + `PostgreSQL`) and traffic generator to establish a baseline.
2. **Telemetry Infrastructure:** Inspect existing instrumentation and configure OpenTelemetry Collector, Prometheus, Loki, and Tempo.
3. **Telemetry Retrieval & Processing:** Retrieve logs, metrics, and traces into Python and normalize telemetry structures.
4. **Anomaly Detection:** Statistical and Scikit-learn detection for latency, error rates, and resource usage.
5. **Event Correlation & Dependency Analysis:** Correlate cross-telemetry events and map service dependencies.
6. **Root Cause Analysis Engine:** Generate candidates, evaluate supporting/contradictory evidence, and rank probable causes.
7. **Backend Development:** Build Django REST Framework APIs, integrate the intelligence engine, and persist results in PostgreSQL.
8. **Frontend Development:** Build the React dashboard for incidents, dependencies, evidence, and AI-assisted explanations.
9. **AI Explanation & Validation:** Grounded LLM explanations and independent validation against OpenTelemetry Astronomy Shop Demo.

---

## Documentation

- [System Architecture](docs/architecture.md) — Detailed 5-layer architecture, component responsibilities, and design principles.
- [Project Structure](docs/project-structure.md) — Repository folder layout and how directories map to architectural layers.
- [Development Roadmap](docs/developer_roadmap.md) — Phased implementation plan, tasks, and completion criteria.
- [Architecture & Design Decisions](docs/design-decisions.md) — Rationale behind technology choices, data management, and architectural separation.
- [Root Cause Analysis Methodology](docs/root_cause_analysis_engine.md) — Evidence-based RCA pipeline, correlation, ranking, confidence handling, and evaluation metrics.
