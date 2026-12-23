# FaultLens – Development Roadmap

## 1. Overview

This document outlines the planned development strategy for FaultLens, an intelligent, evidence-based root cause analysis platform for distributed systems.

For initial development, FaultLens uses a **minimal custom 3-service Python e-commerce backend** (`Order Service :8001`, `Product Service :8002`, `Payment Service :8003`, `PostgreSQL :5432`) running locally without mandatory Docker or Kubernetes. External open-source benchmarks (**Google Online Boutique** and **OpenTelemetry Astronomy Shop Demo**) remain future validation environments.

The objective is to build **one** domain-independent FaultLens platform incrementally, validating each layer before integrating it into the complete system.

---

## 2. Development Objectives

The primary development objectives are:

- Build a minimal 3-service Python e-commerce backend (`Order`, `Product`, `Payment` + `PostgreSQL`) and traffic generator.
- Inspect existing instrumentation and establish a centralized OpenTelemetry, Prometheus, Loki, and Tempo pipeline.
- Develop a Python-based telemetry retrieval and normalization pipeline.
- Implement statistical and machine learning anomaly detection mechanisms.
- Develop event correlation and service dependency analysis.
- Build an evidence-based root cause analysis engine with explicit ranking and confidence estimation.
- Build Django REST Framework APIs backed by PostgreSQL.
- Develop an interactive React.js incident investigation dashboard.
- Integrate AI-powered, evidence-grounded incident explanations.
- Validate domain independence using OpenTelemetry Astronomy Shop Demo and controlled fault injection.

---

## 3. Development Phases

### Phase 1: Monitored Application Setup

**Objective:**

Build and run the minimal 3-service Django REST Framework e-commerce backend (`Order Service :8001`, `Product Service :8002`, `Payment Service :8003`) locally as independent Django projects backed by local PostgreSQL 18 (`:5432`).

**Tasks:**

1. **PostgreSQL & Environment Setup:** Verify `psql` database authentication on local PostgreSQL 18, create one shared `.venv` and `requirements.txt` for `monitored-app/`, and configure service ports (`8001`, `8002`, `8003`).
2. **Independent Django Projects:** Initialize `order-service`, `product-service`, and `payment-service` as separate Django + DRF projects with basic settings and REST endpoints.
3. **Service Communication & Databases:** Implement HTTP REST service-to-service communication and connect each service to its own PostgreSQL database (`order_db`, `product_db`, `payment_db`) via Django ORM/migrations.
4. **Traffic & Baseline:** Implement `traffic-generator/` scripts, verify normal end-to-end workflows, and establish baseline behaviour.

**Expected Outcome:**

Three independent Python microservices communicating over HTTP REST with PostgreSQL, generating predictable baseline traffic and ready for telemetry instrumentation and controlled fault injection.

---

### Phase 2: Telemetry Infrastructure

**Objective:**

Establish the observability pipeline to collect, store, and inspect logs, metrics, and distributed traces.

**Tasks:**

1. Inspect the 3-service backend's logging and instrumentation needs.
2. Configure OpenTelemetry SDK where additional instrumentation is required.
3. Set up the OpenTelemetry Collector.
4. Configure Prometheus (metrics), Grafana Loki (logs), and Grafana Tempo (traces).
5. Verify telemetry collection and storage across all three backends.

**Expected Outcome:**

A functional observability infrastructure storing metrics, logs, and traces from Google Online Boutique.

---

### Phase 3: Telemetry Retrieval and Processing

**Objective:**

Connect Python to the telemetry backends and normalize incoming operational data for analysis.

**Tasks:**

1. Connect Python query adapters to Prometheus, Loki, and Tempo.
2. Retrieve logs, metrics, and distributed traces for target services and time windows.
3. Normalize timestamps, service identifiers, and metadata.
4. Preprocess telemetry and develop common telemetry data structures (`Pandas`, `NumPy`).

**Expected Outcome:**

A structured telemetry processing pipeline that converts raw telemetry into analysis-ready records.

---

### Phase 4: Anomaly Detection

**Objective:**

Identify abnormal behaviour across monitored services.

**Tasks:**

1. Implement statistical anomaly detection (baselines, moving averages, Z-score).
2. Explore Scikit-learn algorithms (e.g., Isolation Forest, Local Outlier Factor).
3. Detect abnormal latency, error rates, resource usage, and other telemetry signals.
4. Output structured anomaly events with timestamps and service metadata.

**Expected Outcome:**

An anomaly detection engine capable of flagging abnormal service behaviour.

---

### Phase 5: Event Correlation and Dependency Analysis

**Objective:**

Connect related telemetry events and map service dependencies to trace failure propagation.

**Tasks:**

1. Correlate events across logs, metrics, and traces.
2. Analyze temporal relationships between anomalies.
3. Extract and maintain service dependency relationships.
4. Identify relationships between downstream symptoms and upstream causes.

**Expected Outcome:**

A correlation and dependency analysis layer that groups related symptoms into coherent incident contexts.

---

### Phase 6: Root Cause Analysis Engine

**Objective:**

Generate, evaluate, and rank probable root causes using verifiable telemetry evidence.

**Tasks:**

1. Generate root cause candidates from correlated incidents and dependency paths.
2. Evaluate supporting and contradictory evidence across all signals.
3. Rank probable causes using an explicit, interpretable scoring method.
4. Estimate confidence and surface uncertainty when evidence is insufficient.
5. Generate structured RCA investigation results.

**Expected Outcome:**

An explainable RCA engine producing ranked root cause candidates with traceable evidence.

---

### Phase 7: Backend Development

**Objective:**

Expose FaultLens capabilities through structured REST APIs and persist investigation records.

**Tasks:**

1. Develop Django REST Framework APIs for incidents, services, and investigations.
2. Integrate the Python intelligence engine with the backend.
3. Manage incident lifecycles and investigation records.
4. Store structured investigation results, candidates, and evidence references in PostgreSQL.

**Expected Outcome:**

A functional backend API managing incidents, investigations, and RCA outputs.

---

### Phase 8: Frontend Development

**Objective:**

Provide an interactive web dashboard for investigating incidents and inspecting RCA evidence.

**Tasks:**

1. Develop the React.js dashboard.
2. Display active incidents and investigation results.
3. Visualize supporting/contradictory evidence and service dependency graphs.
4. Present root cause rankings and AI-assisted incident explanations.

**Expected Outcome:**

An interactive FaultLens dashboard for end-to-end incident investigation.

---

### Phase 9: AI Explanation & Independent Validation *(Proposed)*

**Objective:**

Integrate evidence-grounded LLM explanations and validate FaultLens across a second distributed application.

**Tasks:**

1. Integrate LLM API to summarize structured RCA findings and recommend next steps (without inventing root causes).
2. Run controlled fault-injection scenarios on Google Online Boutique and measure RCA accuracy.
3. Validate FaultLens on **OpenTelemetry Astronomy Shop Demo** to verify domain-independent investigation.

**Expected Outcome:**

An end-to-end, validated, evidence-based RCA platform tested across two independent distributed applications.
