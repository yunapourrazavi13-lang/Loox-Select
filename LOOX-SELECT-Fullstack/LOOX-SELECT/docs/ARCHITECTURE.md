# Architecture

- React + TypeScript + Vite frontend.
- FastAPI REST API under `/api/v1`.
- SQLAlchemy 2 ORM; PostgreSQL in Docker, SQLite is supported for quick local development.
- JWT bearer authentication; Argon2 password hashing.
- Roles: customer and admin. Public registration never grants admin privileges.
- Server-side order pricing, stock checks, wallet balance checks and atomic order/payment transaction.
- UTC timestamps are stored; `/time` exposes Tehran-local display time.
- Demo wallet and simulated payment are not a real payment gateway.

## Data model

Users, wallets, wallet transactions, brands, products, orders, order items and reviews are relational. Product SKU, email and order number are unique. Order items snapshot product title, volume and price to preserve historical order totals.

## Product catalog

The CSV importer upserts by SKU. Real catalog rows must be sourced lawfully and retain provenance/permission evidence outside this minimal schema. Synthetic data is marked `is_demo=true`; do not present it as verified commercial inventory.

Admin bootstrap is an operator-only CLI (`python -m app.create_admin`). There is no public admin registration route.
