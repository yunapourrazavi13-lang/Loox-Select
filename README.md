# LOOX SELECT
Luxury perfume e-commerce starter (React + Django REST Framework).

## Requirements
- Python 3.11+ (Python 3.15 may not yet be supported by every dependency)
- Node.js 22.12+
- PostgreSQL 16+ (optional for first run; SQLite is configured by default)
- Git

## Run backend (Windows PowerShell)
```powershell
cd backend
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Backend: http://127.0.0.1:8000/
Admin: http://127.0.0.1:8000/admin/
API products: http://127.0.0.1:8000/api/products/

## Run frontend (new terminal)
```powershell
cd frontend
npm install
npm run dev
```
Frontend: http://localhost:5173/

## Notes
- This is a runnable foundation, not a production-ready marketplace.
- Product catalog starts with sample products. The requested 5,000 listings need a licensed/authorized dataset and a data-import process; no scraped Digikala/Torob reviews are included.
- Checkout is DEMO ONLY. It never collects real card numbers, CVV2, expiry, or real OTP. It uses a simulated payment confirmation.
- Before deployment: configure PostgreSQL, environment secrets, HTTPS, backups, logging, rate limits, authentication hardening, image storage, and payment provider integration.
