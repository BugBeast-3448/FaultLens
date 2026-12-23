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

1. **Monitored Application Layer** — Simulated e-commerce microservices (`API Gateway`, `User`, `Order`, `Payment`, `Inventory`, `Database`) emitting logs, metrics, and traces.
2. **Telemetry Collection Layer** — `OpenTelemetry SDK` and `OpenTelemetry Collector` processing pipeline.
3. **Telemetry Storage & Processing Layer** — `Prometheus` (metrics), `Grafana Loki` (logs), `Grafana Tempo` (traces), and `Grafana` visualization.
4. **Intelligence & RCA Layer** — Telemetry Retrieval → Processing → Anomaly Detection → Event Correlation → Dependency Analysis → Root Cause Analysis → Evidence Ranking → AI Explanation.
5. **Application & Presentation Layer** — `Django REST Framework` + `PostgreSQL` → `React.js` Dashboard (System Health, Incidents, RCA, Evidence, Reports).

```text
+-------------------------------------------------------------------+
| 1. MONITORED APPLICATION LAYER                                    |
|    API Gateway | User | Order | Payment | Inventory | Database    |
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

1. **Foundation & Telemetry:** Project setup, Docker environment, simulated microservices, and OpenTelemetry pipeline.
2. **Monitoring & Anomaly Detection:** Dashboard, Prometheus/Loki/Tempo/Grafana integration, and initial anomaly detection.
3. **Event Correlation:** Cross-telemetry correlation and service dependency mapping.
4. **Root Cause Engine:** Evidence-based cause ranking and failure-propagation analysis.
5. **AI Investigation & Reporting:** Evidence-grounded incident explanations and structured reports.
6. **Evaluation & Optimization:** Fault-injection testing (e.g., DB pool exhaustion, CPU/memory spikes, network latency) measured by detection precision/recall, Top-1/Top-3 RCA accuracy, false-positive rate, and time to diagnosis.

---

## Documentation

- [System Architecture](docs/architecture.md) — Detailed 5-layer architecture, component responsibilities, and design principles.
- [Project Structure](docs/project-structure.md) — Repository folder layout and how directories map to architectural layers.
- [Development Roadmap](docs/developer_roadmap.md) — Phased implementation plan, tasks, and completion criteria.
- [Architecture & Design Decisions](docs/design-decisions.md) — Rationale behind technology choices, data management, and architectural separation.
- [Root Cause Analysis Methodology](docs/root_cause_analysis_engine.md) — Evidence-based RCA pipeline, correlation, ranking, confidence handling, and evaluation metrics.
