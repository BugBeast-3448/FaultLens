# FaultLens Monitored Application (`monitored-app/`)

Minimal 3-service Django REST Framework e-commerce backend backed by local PostgreSQL 18 (`order_db`, `product_db`, `payment_db`).

| Service | Port | Database | Purpose |
|---|---|---|---|
| `order-service` | `8001` | `order_db` | Order creation and coordination across Product & Payment |
| `product-service` | `8002` | `product_db` | Product catalog and atomic inventory reserve/release |
| `payment-service` | `8003` | `payment_db` | Simulated payment processing and transaction records |

---

## 1. Environment Setup

Copy `monitored-app/.env.example` to `monitored-app/.env` and set your PostgreSQL password:

```powershell
Copy-Item monitored-app\.env.example monitored-app\.env
```

## 2. Run Migrations

Run migrations for each independent Django project using the shared `.venv`:

```powershell
monitored-app\.venv\Scripts\python.exe monitored-app\product-service\manage.py migrate
monitored-app\.venv\Scripts\python.exe monitored-app\payment-service\manage.py migrate
monitored-app\.venv\Scripts\python.exe monitored-app\order-service\manage.py migrate
```

## 3. Start All Three Services (3 Separate Terminals)

```powershell
# Terminal 1 — Product Service (8002)
monitored-app\.venv\Scripts\python.exe monitored-app\product-service\manage.py runserver 8002

# Terminal 2 — Payment Service (8003)
monitored-app\.venv\Scripts\python.exe monitored-app\payment-service\manage.py runserver 8003

# Terminal 3 — Order Service (8001)
monitored-app\.venv\Scripts\python.exe monitored-app\order-service\manage.py runserver 8001
```

## 4. Generate Baseline Traffic

```powershell
monitored-app\.venv\Scripts\python.exe monitored-app\traffic-generator\generate_traffic.py --count 10 --delay 0.5
```
