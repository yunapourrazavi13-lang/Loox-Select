"""Create or promote an administrator using environment variables; never expose public admin signup."""
import os
from sqlalchemy import select
from .database import Base, engine, SessionLocal
from .models import User, Wallet
from .security import hash_password
Base.metadata.create_all(engine)
email=os.environ.get("ADMIN_EMAIL")
password=os.environ.get("ADMIN_PASSWORD")
name=os.environ.get("ADMIN_NAME","LOOX Administrator")
if not email or not password or len(password)<12:
    raise SystemExit("Set ADMIN_EMAIL and ADMIN_PASSWORD (minimum 12 characters).")
with SessionLocal() as db:
    user=db.scalar(select(User).where(User.email==email.lower()))
    if user:
        user.role="admin"
        if not user.wallet: user.wallet=Wallet(balance_rial=0)
    else:
        user=User(email=email.lower(),full_name=name,password_hash=hash_password(password),role="admin")
        user.wallet=Wallet(balance_rial=0)
        db.add(user)
    db.commit()
print(f"Administrator ready: {email}")
