# LOOX SELECT — starter update 1.1

A Persian RTL luxury perfume storefront built with React/Vite and Django REST Framework.

## Frontend

```powershell
cd frontend
npm.cmd install
npm.cmd run dev
```

Open http://localhost:5173

## Backend

```powershell
cd backend
py -m venv venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py load_demo
python manage.py runserver
```

The storefront has demo product data if the backend is not running. With the backend running, products are loaded from Django.

## Included in update 1.1

- Functional product search, brand/gender filters and sorting
- Product detail dialog with product description, scent family, volume, notes, season, longevity, stock and review display when available
- Add-to-cart, quantity controls, remove item and cart total
- Favorites toggle
- Newsletter email validation (demo only)
- Demo checkout form for recipient name, mobile and delivery address; it does not collect bank-card details or process real payments
- Clear messaging for account features that are not yet connected to a real authentication system
- Compatible Vite 6 + React plugin version pin

## Important limitations

This is still a demo/starter, not a production store. Login, persistent customer accounts, saved orders, real inventory reservation, real delivery scheduling/maps, and real payment gateway integration are not implemented. Demo checkout only validates basic delivery fields and shows a local success notice. Product images use remote image URLs and need licensed final product photography before launch.
