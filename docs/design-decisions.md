# FaultLens – Architecture and Design Decisions

## 1. Overview

This document records the major architectural and technical decisions made during the development of FaultLens.

It explains the reasoning behind technology selection, component separation, data management, and system design.

The purpose is to maintain architectural consistency and provide a reference for future development.

---

## 2. Technology Selection Decisions

### 2.1 Python for the Intelligence Engine

**Decision:**

Python will be used as the primary programming language for the intelligence and root cause analysis components.

**Reasoning:**

- Extensive ecosystem for data processing and analysis.
- Strong support for machine learning.
- Availability of numerical and statistical libraries.
- Suitable for developing anomaly detection algorithms.
- Easy integration with LLM APIs.
- Rapid experimentation and algorithm development.

**Alternatives Considered:**

- Java
- C++

**Rationale:**

Python provides a more suitable ecosystem for the data analysis and machine learning requirements of FaultLens.

---

### 2.2 Django REST Framework for Backend Development

**Decision:**

Django REST Framework will be used to develop **both** the main FaultLens backend and all three monitored microservices (`Order Service`, `Product Service`, and `Payment Service`). Each monitored microservice will be an independently executable Django project with its own endpoints, logic, and service boundaries (not a monolith). FastAPI is not part of the initial implementation.

**Reasoning:**

- Focus development effort on FaultLens rather than maintaining multiple backend frameworks.
- Built-in authentication, ORM, serializers, and PostgreSQL integration.
- Consistent REST API development across monitored services and the main platform.

**Alternatives Considered:**

- FastAPI
- Flask
- Express.js

**Rationale:**

Django REST Framework provides a mature application framework and simplifies the development of structured backend functionality.

---

### 2.3 React.js for Frontend Development

**Decision:**

React.js will be used to build the FaultLens dashboard.

**Reasoning:**

- Component-based development.
- Reusable UI components.
- Suitable for interactive dashboards.
- Flexible state management.
- Support for data visualization libraries.
- Integration with REST APIs.

**Rationale:**

FaultLens requires an interactive interface for incident investigation, service monitoring, dependency visualization, and evidence presentation.

---

### 2.4 PostgreSQL for Application Data

**Decision:**

PostgreSQL will be used as the primary relational database for application-level information.

**Reasoning:**

- Relational data management.
- ACID transaction support.
- Structured query capabilities.
- Foreign key relationships.
- JSONB support for flexible structured information.
- Integration with Django ORM.

**Data Managed:**

- Users.
- Monitored services.
- Incidents.
- Investigations.
- Root cause candidates.
- Evidence references.
- Recommendations.
- Investigation reports.

**Design Consideration:**

PostgreSQL will not act as the primary storage backend for high-volume raw telemetry.

Specialized telemetry systems will handle metrics, logs, and distributed traces.

---

### 2.5 OpenTelemetry for Telemetry Instrumentation

**Decision:**

OpenTelemetry will be used to instrument monitored applications and standardize telemetry generation and collection.

**Reasoning:**

- Open-source observability framework.
- Vendor-neutral instrumentation.
- Support for logs, metrics, and traces.
- Standardized telemetry data formats.
- Distributed tracing support.
- Integration with multiple observability backends.

**Rationale:**

Using OpenTelemetry reduces dependency on individual telemetry vendors and provides a consistent instrumentation approach across services.

---

### 2.6 Prometheus for Metrics Storage

**Decision:**

Prometheus will be used to collect, store, and query application metrics.

**Reasoning:**

- Time-series data storage.
- PromQL query language.
- Monitoring support.
- Integration with Grafana.
- Suitable for application and infrastructure metrics.

---

### 2.7 Grafana Loki for Log Aggregation

**Decision:**

Grafana Loki will be used for centralized application log storage and querying.

**Reasoning:**

- Centralized log aggregation.
- Label-based log organization.
- LogQL querying.
- Integration with Grafana.
- Compatibility with OpenTelemetry-based collection pipelines.

---

### 2.8 Grafana Tempo for Distributed Tracing

**Decision:**

Grafana Tempo will be used for distributed trace storage and retrieval.

**Reasoning:**

- Designed for distributed tracing.
- OpenTelemetry compatibility.
- Trace ID-based retrieval.
- Integration with Grafana.
- Support for investigating service-to-service communication.

---

### 2.9 Grafana for Observability Visualization

**Decision:**

Grafana will be used to visualize telemetry during development and observability operations.

**Reasoning:**

- Unified visualization of metrics, logs, and traces.
- Integration with Prometheus, Loki, and Tempo.
- Dashboard creation.
- Telemetry exploration.

**Design Consideration:**

Grafana will complement the FaultLens React dashboard rather than replace it.

React will provide the main application interface and RCA-specific investigation experience.

---

### 2.10 Scikit-learn for Initial Anomaly Detection

**Decision:**

Scikit-learn will be used to experiment with machine learning-based anomaly detection.

**Reasoning:**

- Availability of established machine learning algorithms.
- Suitable for structured telemetry features.
- Easy experimentation.
- Support for unsupervised learning.
- Integration with NumPy and Pandas.

Initial algorithms may include:

- Isolation Forest.
- Local Outlier Factor.
- Statistical detection methods.

Algorithm selection will depend on evaluation results.

---

### 2.11 Docker for Containerization

**Decision:**

Docker will be used to containerize monitored services and supporting infrastructure.

**Reasoning:**

- Consistent execution environments.
- Service isolation.
- Easier application deployment.
- Reproducible development environments.
- Suitable for simulated microservices.

---

### 2.12 LLM API for AI Explanation

**Decision:**

An LLM API will be integrated for generating human-readable incident explanations and recommendations.

**Reasoning:**

- Natural language incident summaries.
- Explanation of structured RCA findings.
- Investigation recommendations.
- Improved readability of technical results.

**Important Design Principle:**

The LLM will not independently determine the root cause.

The RCA engine will generate and rank root cause candidates using telemetry evidence. The LLM will explain those structured findings.

---

## 3. Architectural Design Decisions

### 3.1 Separate Intelligence Engine

**Decision:**

The intelligence engine will remain logically independent of the Django backend.

**Reasoning:**

- Independent development and testing.
- Clear separation of responsibilities.
- Easier algorithm experimentation.
- Reduced coupling.
- Potential for independent scaling in future versions.

**Design:**

```text
backend/
    Application APIs
    Authentication
    Incident Management
    Investigation Management

intelligence/
    Telemetry Retrieval
    Preprocessing
    Anomaly Detection
    Event Correlation
    Dependency Analysis
    Root Cause Analysis
    Evidence Ranking
    AI Explanation
```

---

### 3.2 Specialized Telemetry Storage

**Decision:**

Different telemetry types will use specialized storage backends.

**Reasoning:**

Logs, metrics, and distributed traces have different data structures and querying requirements.

**Design:**

| Data Type | Storage Backend |
|---|---|
| Metrics | Prometheus |
| Logs | Grafana Loki |
| Distributed Traces | Grafana Tempo |
| Application Data | PostgreSQL |

---

### 3.3 Evidence-Based Root Cause Analysis

**Decision:**

Root cause identification will be based on telemetry evidence and service relationships.

**Reasoning:**

Anomaly detection alone cannot establish the underlying cause of an incident.

The RCA engine must evaluate:

- Temporal relationships.
- Service dependencies.
- Trace relationships.
- Supporting telemetry.
- Contradictory evidence.

Root cause candidates will be ranked according to a defined investigation methodology.

---

### 3.4 Separation of Detection and Diagnosis

**Decision:**

Anomaly detection and root cause analysis will remain separate components.

**Reasoning:**

An abnormal observation does not necessarily represent the underlying cause.

Anomaly detection identifies unusual behaviour, while RCA investigates the reasons behind that behaviour.

---

### 3.5 Human-in-the-Loop Approach

**Decision:**

FaultLens will initially focus on incident investigation and recommendations rather than automatic remediation.

**Reasoning:**

Production changes can have significant consequences.

Engineers should review and authorize potentially disruptive corrective actions.

---

### 3.6 Incremental Development

**Decision:**

The platform will be developed incrementally, with each major component validated before integration.

**Reasoning:**

- Reduces development complexity.
- Makes debugging easier.
- Allows independent testing.
- Helps identify architectural problems early.
- Avoids unnecessary infrastructure complexity.

---

### 3.7 Minimal Custom Monitored Backend for Initial Development

**Decision:**

For initial development, FaultLens will use a **minimal custom 3-service Python e-commerce backend** (`Order Service :8001`, `Product Service :8002`, `Payment Service :8003`, `PostgreSQL :5432`) running as independent local HTTP REST processes without mandatory Docker or Kubernetes setup. **Google Online Boutique** and **OpenTelemetry Astronomy Shop Demo** remain potential external validation environments for future development.

**Reasoning:**

- Avoids the setup and orchestration overhead of Kubernetes/Docker during early development.
- Maintains complete control over application behaviour, predictable traffic generation, and controlled failure injection with known ground-truth causes.
- Keeps focus on building FaultLens itself rather than configuring external applications, while preserving domain independence for future external validation.

---

## 4. Data Management Decisions

### 4.1 Structured Application Data

The existing local **PostgreSQL 18** instance (`postgresql-x64-18` on Windows port `5432`) will be reused with four logically separate databases (proposed, not yet created), using **Django ORM**, **Psycopg**, and **Django migrations** per project:

| Database | Owner | Stored Data |
|---|---|---|
| `order_db` | Order Service (`:8001`) | Orders, order status, timestamps |
| `product_db` | Product Service (`:8002`) | Products, prices, inventory |
| `payment_db` | Payment Service (`:8003`) | Payment records, transaction references, payment status |
| `faultlens_db` | FaultLens Backend | Users, incidents, investigations, RCA results, evidence |

Each monitored microservice owns its database with no direct cross-service database access; services communicate strictly via HTTP REST APIs. For initial Python environment management, the three monitored services share one `.venv` and common `requirements.txt` while remaining independently executable.

### 4.2 Raw Telemetry

Raw telemetry will remain in specialized telemetry backends.

### 4.3 Investigation Results

Structured RCA results, evidence references, and investigation metadata will be stored in PostgreSQL.

### 4.4 Sensitive Configuration

Credentials, API keys, and environment-specific settings will be managed through environment variables rather than hardcoded values.

---

## 5. Future Architectural Decisions

The following technologies and approaches may be evaluated as the platform evolves:

- Redis for caching and temporary data management.
- Celery for background task execution.
- Graph databases for advanced dependency analysis.
- Advanced causal inference algorithms.
- Intelligent investigation agents.
- Distributed processing infrastructure.

These are potential future enhancements and are not part of the initial technology stack.

---

## 6. Decision Review

Architectural decisions may be revised when:

- Performance requirements change.
- New technical limitations are discovered.
- Evaluation results indicate a better approach.
- New requirements are introduced.
- The system needs to support larger workloads.

Every significant change should be documented with its reasoning and impact.

**FaultLens: Making Production Failures Explainable.**
