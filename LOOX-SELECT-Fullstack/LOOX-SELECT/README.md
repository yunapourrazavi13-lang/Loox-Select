# LOOX SELECT — Luxury Perfume Commerce

A runnable full-stack development project with Persian RTL storefront, FastAPI backend, SQLAlchemy, PostgreSQL, JWT authentication, customer wallet demo, simulated checkout, order history, product filters, reviews endpoint, and an admin metrics endpoint.

> **Demo-only financial environment:** wallet top-ups and payments are fictional. No real card data is collected and no bank transaction occurs. Do not deploy the demo wallet as a real payment system.

## Quick start — Windows 11 / PowerShell

### Option A: Docker (recommended)

```powershell
Copy-Item .env.example .env
# Change SECRET_KEY in .env before exposing the app.
docker compose up --build
```

Open storefront: http://localhost:5173  
API docs: http://localhost:8000/docs  
Health: http://localhost:8000/api/v1/health

Seed a clearly fictional demo catalog:

```powershell
docker compose exec api python -m app.seed
```

### Option B: Run locally

Terminal 1 — backend:

```powershell
cd backend
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
$env:DATABASE_URL = "sqlite:///./loox.db"
$env:SECRET_KEY = "local-development-only-change-me"
python -m app.seed
uvicorn app.main:app --reload
```

Terminal 2 — frontend:

```powershell
cd frontend
npm.cmd install
npm.cmd run dev
```

Open http://localhost:5173. For local API access the frontend uses `http://localhost:8000/api/v1`.

## Create the first administrator

Public registration can never create an admin. In a backend shell, set a private admin email and a 12+ character password, then run:

```powershell
$env:ADMIN_EMAIL = "admin@example.test"
$env:ADMIN_PASSWORD = "replace-with-a-long-private-password"
python -m app.create_admin
```

Do not commit these credentials.

## First use

1. Register a customer account in the storefront.
2. Use the account bar to add fictional wallet credit.
3. Add demo products to the cart.
4. Complete checkout using recipient, mobile and address.
5. The backend checks stock and wallet funds, then writes an order, snapshots line prices, deducts inventory and wallet funds in one database transaction.

## API overview

- `POST /api/v1/auth/register`, `POST /api/v1/auth/login`, `GET /api/v1/auth/me`
- `GET /api/v1/products`, `GET /api/v1/products/{id}`, `GET /api/v1/brands`
- `GET /api/v1/wallet`, `POST /api/v1/wallet/top-up`
- `POST /api/v1/orders/checkout`, `GET /api/v1/orders`
- `POST /api/v1/products/{id}/reviews`
- `GET /api/v1/admin/dashboard`, `POST /api/v1/admin/products`
- `GET /api/v1/health`, `GET /api/v1/time`

Swagger/OpenAPI is generated at `/docs`.

## Catalog import

Use `data/products.example.csv` as a template. Import legally obtained/verified data:

```powershell
cd backend
python ..\scripts\import_products.py ..\data\products.csv
```

The included seed catalog is deliberately fictional and small. The importer supports 5,000+ rows; it does not invent or scrape real-world identities. Verify product data, image rights, and source permissions before publishing.

## Tests

```powershell
cd backend
$env:DATABASE_URL = "sqlite:///./test-loox.db"
pytest
```

## Important production hardening still required

This is a functional development foundation, not a certified production commerce deployment. Before public launch: configure HTTPS/reverse proxy, strong secrets, secure cookie/session strategy if needed, migrations and backup policy, rate limiting, email verification/password reset, audit trails for all admin mutations, admin bootstrap through a protected operational command, full RBAC management, CSRF policy for cookie auth, observability, image storage/CDN, delivery provider and licensed map provider, real payment provider integration with signed callbacks/idempotency, inventory reservation/expiry, delivery capacity locking, comprehensive frontend/end-to-end tests, accessibility review, and load/security testing. The admin role must be granted out-of-band; public registration cannot create administrators.

## License and product data

This code bundle is provided as a project starter. Product demo records and sample text are fictional. Remote Unsplash imagery is illustrative; replace with owned or licensed perfume photography before commercial launch.
