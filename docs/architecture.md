# FaultLens — System Architecture

## 1. Architecture Overview

FaultLens follows a modular, layered architecture designed to investigate production incidents in distributed applications.

The system collects telemetry from monitored applications, processes and correlates the collected data, identifies abnormal behaviour, investigates service dependencies, and ranks probable root causes using supporting evidence. An AI-powered explanation layer converts those structured findings into readable incident reports and actionable recommendations.

The architecture is divided into **five primary layers**:

1. **Monitored Application Layer**
2. **Telemetry Collection Layer**
3. **Telemetry Storage and Processing Layer**
4. **Intelligence and Root Cause Analysis Layer**
5. **Application and Presentation Layer**

---

## 2. High-Level System Architecture

```text
                         FAULTLENS
              Intelligent Root Cause Analysis
                           Platform

+-------------------------------------------------------------+
|                  1. MONITORED APPLICATION LAYER             |
|                                                             |
|                     Order Service (:8001)                   |
|                  (Django REST -> order_db)                  |
|                              |                              |
|                    +---------+---------+                    |
|                    v                   v                    |
|          Product Service (:8002)  Payment Service (:8003)   |
|        (Django REST -> product_db)(Django REST -> payment_db|
|                                                             |
|       Logs             Metrics              Traces          |
+-----------------------------+-------------------------------+
                              |
                              v
+-------------------------------------------------------------+
|                  2. TELEMETRY COLLECTION LAYER              |
|                                                             |
|                  OpenTelemetry SDK                          |
|                           |                                 |
|                           v                                 |
|                OpenTelemetry Collector                      |
|                           |                                 |
|               Telemetry Processing Pipeline                 |
+-----------------------------+-------------------------------+
                              |
                              v
+-------------------------------------------------------------+
|             3. TELEMETRY STORAGE AND PROCESSING             |
|                                                             |
|       +-------------+  +-------------+  +-------------+     |
|       | Prometheus  |  |    Loki     |  |    Tempo    |     |
|       |   Metrics   |  |    Logs     |  |   Traces    |     |
|       +-------------+  +-------------+  +-------------+     |
|                                                             |
|                    Grafana Visualization                    |
+-----------------------------+-------------------------------+
                              |
                              v
+-------------------------------------------------------------+
|              4. INTELLIGENCE AND RCA LAYER                  |
|                                                             |
|              Telemetry Retrieval Engine                     |
|                           |                                 |
|                           v                                 |
|              Telemetry Processing Engine                    |
|                           |                                 |
|                           v                                 |
|              Anomaly Detection Engine                       |
|                           |                                 |
|                           v                                 |
|               Event Correlation Engine                      |
|                           |                                 |
|                           v                                 |
|                Dependency Analysis Engine                   |
|                           |                                 |
|                           v                                 |
|                 Root Cause Analysis Engine                  |
|                           |                                 |
|                           v                                 |
|                  Evidence Ranking Engine                    |
|                           |                                 |
|                           v                                 |
|                 AI Explanation Engine                       |
+-----------------------------+-------------------------------+
                              |
                              v
+-------------------------------------------------------------+
|                5. APPLICATION & PRESENTATION LAYER          |
|                                                             |
|                 Django REST Framework                       |
|                           |                                 |
|                           v                                 |
|                       PostgreSQL                            |
|                           |                                 |
|                           v                                 |
|                    React.js Dashboard                       |
|                                                             |
|   System Health | Incidents | RCA | Evidence | Reports      |
+-------------------------------------------------------------+
```

---

## 3. Layer Responsibilities

### Layer 1: Monitored Application Layer

Contains the distributed application monitored by FaultLens. For initial development, FaultLens uses a **minimal custom 3-service Python e-commerce backend**—each implemented as an independent **Django REST Framework** project running locally over HTTP REST APIs (no Docker or Kubernetes required initially).

| Component | Port | Database | Responsibility |
|---|---|---|---|
| **Order Service** | `8001` | `order_db` | Create/retrieve orders, manage order status, coordinate Product & Payment services via REST |
| **Product Service** | `8002` | `product_db` | Add/retrieve products, check availability, update inventory |
| **Payment Service** | `8003` | `payment_db` | Simulate payment processing, maintain status, simulate payment failures |
| **FaultLens Backend** *(Layer 5)* | — | `faultlens_db` | Users, incidents, investigations, RCA results, evidence |

Each monitored microservice owns its own database (no cross-service DB access; communication happens strictly via HTTP REST APIs). All four databases are proposed to run on the same local PostgreSQL 18 server (`localhost:5432`). External open-source benchmarks (**Google Online Boutique** and **OpenTelemetry Astronomy Shop Demo**) remain potential future validation environments. Each service remains decoupled from FaultLens and emits **logs**, **metrics**, and **distributed traces**.

---

### Layer 2: Telemetry Collection Layer

Uses **OpenTelemetry** (`OpenTelemetry SDK` + `OpenTelemetry Collector`) as the central telemetry pipeline:

- **SDK:** Instruments monitored services to emit logs, metrics, and traces.
- **Collector:** Receives, batches, filters, enriches with resource attributes, and exports telemetry to the storage backends.

---

### Layer 3: Telemetry Storage and Processing Layer

Stores and visualizes collected telemetry using dedicated observability backends:

| Component | Signal | Query Interface |
|---|---|---|
| **Prometheus** | Time-series metrics | PromQL |
| **Grafana Loki** | Application logs | LogQL |
| **Grafana Tempo** | Distributed traces | TraceQL / trace lookup APIs |
| **Grafana** | Internal dashboards | Unified exploration across all three |

---

### Layer 4: Intelligence and Root Cause Analysis (RCA) Layer

The core analytical pipeline of FaultLens:

1. **Telemetry Retrieval:** Query adapters fetch metrics, logs, and traces for incident time windows without coupling the RCA engine to a specific backend.
2. **Telemetry Processing:** Normalizes timestamps, extracts service/resource attributes, cleans data, and builds time-windowed features (`Python`, `Pandas`, `NumPy`).
3. **Anomaly Detection:** Flags abnormal behaviour using thresholds, statistical methods, and `Scikit-learn` (e.g., Isolation Forest).
4. **Event Correlation:** Connects related symptoms across services using timestamps, trace IDs, service identifiers, and event sequences.
5. **Dependency Analysis:** Maps service-to-service and service-to-database relationships from traces and configuration to trace failure propagation.
6. **Root Cause Analysis & Evidence Ranking:** Evaluates candidate causes using explicit evidence scoring and confidence estimation (separating correlation from causation).
7. **AI Explanation Engine:** Sends structured RCA findings and supporting evidence to an **LLM API** to generate human-readable summaries and next-step recommendations. The LLM explains verified evidence rather than inventing root causes independently.

---

### Layer 5: Application and Presentation Layer

- **Django REST Framework:** Exposes APIs for authentication, incidents, service metadata, RCA results, evidence, and reports.
- **PostgreSQL:** Stores users, service metadata, incidents, root cause candidates, evidence references, and historical reports (while high-volume raw telemetry stays in Prometheus/Loki/Tempo).
- **React.js Dashboard:** Provides system health views, active incidents, service dependency graphs, telemetry exploration, RCA evidence visualization, and incident reports.

---

## 4. Design Principles

- **Modularity:** Collection, storage, processing, RCA, and UI remain independently maintainable.
- **Evidence-Based Investigation:** Every ranked root cause must be backed by identifiable telemetry evidence.
- **Separation of Responsibilities:** The RCA engine evaluates evidence; the LLM only explains structured findings.
- **Explainability:** Candidate scores and rankings remain transparent and traceable.
- **Decoupling:** Monitored applications remain independent of FaultLens internals.
