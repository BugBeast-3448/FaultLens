# FaultLens — Project Structure

This document describes how the FaultLens repository is organized on disk and what each top-level directory is responsible for.

---

## Directory Layout

```text
faultlens/
│
├── backend/                  # Django & Django REST Framework application
│   ├── config/               # Project settings, URLs, WSGI/ASGI configuration
│   ├── apps/
│   │   ├── incidents/        # Incident models, lifecycle, and management
│   │   ├── services/         # Monitored service metadata and dependency config
│   │   ├── investigations/   # Investigation workflow0s and RCA result storage
│   │   └── reports/          # Incident report generation and history
│   ├── api/                  # REST API endpoints and serializers
│   ├── requirements.txt      # Backend Python dependencies
│   └── manage.py
│
├── frontend/                 # React.js web dashboard
│   ├── src/
│   │   ├── components/       # Reusable UI components
│   │   ├── pages/            # Route-level pages
│   │   ├── dashboards/       # Health, incident, and dependency views
│   │   ├── services/         # API client modules for backend communication
│   │   └── hooks/            # Custom React hooks
│   └── package.json
│
├── intelligence/             # Core telemetry processing and RCA Python modules
│   ├── ingestion/            # Query adapters for Prometheus, Loki, and Tempo
│   ├── preprocessing/        # Timestamp normalization and event cleaning
│   ├── feature_extraction/   # Time-window aggregation and feature engineering
│   ├── anomaly_detection/    # Threshold, statistical, and Scikit-learn detectors
│   ├── correlation/          # Cross-telemetry and temporal event correlation
│   ├── dependency_analysis/  # Service dependency graph construction & traversal
│   ├── root_cause_analysis/  # Candidate cause generation and RCA logic
│   ├── evidence_evaluation/  # Evidence scoring and confidence ranking
│   └── explanation/          # LLM API integration for evidence-based summaries
│
├── monitored-app/            # Minimal 3-service DRF e-commerce target system (shared .venv)
│   ├── order-service/        # Independent Django project (Port 8001, order_db)
│   │   ├── manage.py
│   │   ├── config/
│   │   └── orders/
│   ├── product-service/      # Independent Django project (Port 8002, product_db)
│   │   ├── manage.py
│   │   ├── config/
│   │   └── products/
│   ├── payment-service/      # Independent Django project (Port 8003, payment_db)
│   │   ├── manage.py
│   │   ├── config/
│   │   └── payments/
│   ├── traffic-generator/    # Python traffic generation scripts
│   ├── requirements.txt      # Shared initial dependencies for monitored services
│   └── README.md             # Monitored app setup & endpoints
│
├── telemetry/                # Observability stack configurations
│   ├── otel-collector/
│   │   └── config.yaml       # OpenTelemetry Collector pipelines
│   ├── prometheus/
│   │   └── prometheus.yml    # Prometheus scrape and metric configs
│   ├── loki/                 # Grafana Loki configuration
│   ├── tempo/                # Grafana Tempo configuration
│   └── grafana/              # Datasources and prebuilt dashboards
│
├── infrastructure/           # Deployment and automation helpers
│   ├── docker/               # Service Dockerfiles
│   └── scripts/              # Setup and utility scripts
│
├── tests/                    # Automated test suites
│   ├── unit/                 # Unit tests for backend and intelligence modules
│   ├── integration/          # End-to-end telemetry and API tests
│   └── evaluation/           # RCA accuracy and fault-injection benchmarks
│
├── docs/                     # Architecture and technical documentation
│   ├── architecture.md       # System architecture and layer responsibilities
│   ├── design-decisions.md   # Technology choices and architectural decisions
│   ├── project-structure.md  # Repository layout (this file)
│   ├── root_cause_analysis_engine.md # Root cause analysis methodology and ranking
│   └── developer_roadmap.md          # Phased development roadmap and milestones
│
├── docker-compose.yml        # Multi-container local development orchestration
├── .env.example              # Environment variable template
├── .gitignore
└── README.md                 # Project overview and roadmap
```

---

## Mapping Between Structure and Architecture

| Directory | Architectural Layer |
|---|---|
| `monitored-app/` | Layer 1 — Monitored Application Layer |
| `telemetry/` | Layers 2 & 3 — Telemetry Collection & Storage |
| `intelligence/` | Layer 4 — Intelligence & Root Cause Analysis Layer |
| `backend/` & `frontend/` | Layer 5 — Application & Presentation Layer |
| `infrastructure/`, `tests/`, `docs/` | Cross-cutting DevOps, Testing, and Documentation |
