from contextlib import asynccontextmanager
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
from uuid import uuid4
from fastapi import FastAPI, Depends, HTTPException, Header, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import select, func, or_
from .database import Base, engine, get_db
from . import models as m
from .schemas import RegisterIn, LoginIn, ProductOut, TopUpIn, CheckoutIn, ReviewIn
from .security import hash_password, verify_password, create_token, decode_token
from .config import settings

@asynccontextmanager
async def lifespan(app:FastAPI):
    Base.metadata.create_all(bind=engine)
    yield
app=FastAPI(title="LOOX SELECT API",version="1.0.0",description="Luxury perfume commerce API — demo payment environment",lifespan=lifespan)
app.add_middleware(CORSMiddleware,allow_origins=[x.strip() for x in settings.cors_origins.split(',')],allow_credentials=True,allow_methods=["*"],allow_headers=["*"])
def current_user(authorization:str|None=Header(default=None),db:Session=Depends(get_db)):
    if not authorization or not authorization.startswith("Bearer "): raise HTTPException(401,"ابتدا وارد حساب کاربری شوید")
    payload=decode_token(authorization[7:])
    if not payload: raise HTTPException(401,"توکن نامعتبر یا منقضی است")
    user=db.get(m.User,int(payload["sub"]))
    if not user: raise HTTPException(401,"کاربر یافت نشد")
    return user
def admin_user(user:m.User=Depends(current_user)):
    if user.role!="admin": raise HTTPException(403,"دسترسی مدیر لازم است")
    return user
@app.get("/api/v1/health")
def health(): return {"status":"ok","service":"loox-select-api","time":datetime.now(timezone.utc).isoformat(),"timezone":"Asia/Tehran"}
@app.get("/api/v1/time")
def local_time(): return {"utc":datetime.now(timezone.utc).isoformat(),"tehran":datetime.now(ZoneInfo("Asia/Tehran")).isoformat()}
@app.post("/api/v1/auth/register")
def register(data:RegisterIn,db:Session=Depends(get_db)):
    if db.scalar(select(m.User).where(m.User.email==data.email.lower())): raise HTTPException(409,"این ایمیل قبلاً ثبت شده است")
    user=m.User(email=data.email.lower(),full_name=data.full_name,password_hash=hash_password(data.password),role="customer")
    user.wallet=m.Wallet(balance_rial=0); db.add(user); db.commit(); db.refresh(user)
    return {"access_token":create_token(user.id,user.role),"token_type":"bearer","user":{"id":user.id,"email":user.email,"full_name":user.full_name,"role":user.role}}
@app.post("/api/v1/auth/login")
def login(data:LoginIn,db:Session=Depends(get_db)):
    user=db.scalar(select(m.User).where(m.User.email==data.email.lower()))
    if not user or not verify_password(data.password,user.password_hash): raise HTTPException(401,"ایمیل یا رمز عبور اشتباه است")
    return {"access_token":create_token(user.id,user.role),"token_type":"bearer","user":{"id":user.id,"email":user.email,"full_name":user.full_name,"role":user.role}}
@app.get("/api/v1/auth/me")
def me(user:m.User=Depends(current_user)): return {"id":user.id,"email":user.email,"full_name":user.full_name,"role":user.role}
@app.get("/api/v1/products")
def products(q:str|None=None,brand:str|None=None,gender:str|None=None,family:str|None=None,min_price:int|None=None,max_price:int|None=None,sort:str="newest",page:int=Query(1,ge=1),limit:int=Query(24,ge=1,le=100),db:Session=Depends(get_db)):
    stmt=select(m.Product).options(joinedload(m.Product.brand)).where(m.Product.is_active==True)
    if q: stmt=stmt.join(m.Brand).where(or_(m.Product.name.ilike(f"%{q}%"),m.Brand.name.ilike(f"%{q}%"),m.Product.notes.ilike(f"%{q}%")))
    elif brand: stmt=stmt.join(m.Brand).where(m.Brand.name.ilike(f"%{brand}%"))
    if gender: stmt=stmt.where(m.Product.gender==gender)
    if family: stmt=stmt.where(m.Product.family==family)
    if min_price is not None: stmt=stmt.where(m.Product.price_rial>=min_price)
    if max_price is not None: stmt=stmt.where(m.Product.price_rial<=max_price)
    if sort=="price_asc": stmt=stmt.order_by(m.Product.price_rial.asc())
    elif sort=="price_desc": stmt=stmt.order_by(m.Product.price_rial.desc())
    else: stmt=stmt.order_by(m.Product.id.desc())
    total=db.scalar(select(func.count()).select_from(stmt.subquery())) or 0
    rows=db.scalars(stmt.offset((page-1)*limit).limit(limit)).unique().all()
    result=[]
    for p in rows:
        d=ProductOut.model_validate(p).model_dump(); d["brand_name"]=p.brand.name; result.append(d)
    return {"items":result,"total":total,"page":page,"limit":limit,"pages":(total+limit-1)//limit}
@app.get("/api/v1/products/{product_id}")
def product_detail(product_id:int,db:Session=Depends(get_db)):
    p=db.scalar(select(m.Product).options(joinedload(m.Product.brand)).where(m.Product.id==product_id,m.Product.is_active==True))
    if not p: raise HTTPException(404,"محصول پیدا نشد")
    d=ProductOut.model_validate(p).model_dump(); d["brand_name"]=p.brand.name
    d["reviews"]=[{"rating":r.rating,"body":r.body,"is_demo":r.is_demo} for r in db.scalars(select(m.Review).where(m.Review.product_id==p.id).limit(20)).all()]
    return d
@app.get("/api/v1/brands")
def brands(db:Session=Depends(get_db)): return [{"id":b.id,"name":b.name,"slug":b.slug} for b in db.scalars(select(m.Brand).order_by(m.Brand.name)).all()]
@app.get("/api/v1/wallet")
def wallet(user:m.User=Depends(current_user),db:Session=Depends(get_db)):
    w=db.scalar(select(m.Wallet).where(m.Wallet.user_id==user.id))
    tx=db.scalars(select(m.WalletTransaction).where(m.WalletTransaction.wallet_id==w.id).order_by(m.WalletTransaction.id.desc()).limit(30)).all()
    return {"balance_rial":w.balance_rial,"transactions":[{"amount_rial":t.amount_rial,"kind":t.kind,"reference":t.reference,"description":t.description,"created_at":t.created_at} for t in tx]}
@app.post("/api/v1/wallet/top-up")
def topup(data:TopUpIn,user:m.User=Depends(current_user),db:Session=Depends(get_db)):
    w=db.scalar(select(m.Wallet).where(m.Wallet.user_id==user.id))
    w.balance_rial+=data.amount_rial; db.add(m.WalletTransaction(wallet_id=w.id,amount_rial=data.amount_rial,kind="credit",reference="TOP-"+uuid4().hex[:16],description="شارژ اعتبار آزمایشی")); db.commit()
    return {"balance_rial":w.balance_rial,"demo":True}
@app.post("/api/v1/orders/checkout")
def checkout(data:CheckoutIn,user:m.User=Depends(current_user),db:Session=Depends(get_db)):
    if not data.items: raise HTTPException(400,"سبد خرید خالی است")
    if not data.recipient.strip() or len(data.phone)<10 or not data.address.strip(): raise HTTPException(422,"اطلاعات گیرنده و نشانی را کامل کنید")
    w=db.scalar(select(m.Wallet).where(m.Wallet.user_id==user.id))
    order_lines=[]; total=0
    for line in data.items:
        p=db.get(m.Product,line.product_id)
        if not p or not p.is_active: raise HTTPException(404,"یکی از محصولات موجود نیست")
        if p.stock<line.quantity: raise HTTPException(409,f"موجودی {p.name} کافی نیست")
        price=p.price_rial*(100-p.discount_percent)//100; total+=price*line.quantity; order_lines.append((p,line.quantity,price))
    if w.balance_rial<total: raise HTTPException(402,"موجودی کیف پول آزمایشی کافی نیست")
    try:
        w.balance_rial-=total
        order=m.Order(order_number="LX-"+uuid4().hex[:12].upper(),user_id=user.id,total_rial=total,recipient=data.recipient,phone=data.phone,address=data.address,delivery_date=data.delivery_date,delivery_window=data.delivery_window,status="paid_demo")
        db.add(order); db.flush()
        for p,qty,price in order_lines:
            p.stock-=qty; db.add(m.OrderItem(order_id=order.id,product_id=p.id,product_name=p.name,volume_ml=p.volume_ml,quantity=qty,unit_price_rial=price))
        db.add(m.WalletTransaction(wallet_id=w.id,amount_rial=-total,kind="debit",reference="PAY-"+uuid4().hex[:16],description="پرداخت آزمایشی سفارش "+order.order_number))
        db.commit(); db.refresh(order)
    except Exception:
        db.rollback(); raise
    return {"order_number":order.order_number,"status":order.status,"total_rial":total,"wallet_balance_rial":w.balance_rial,"demo":True,"message":"پرداخت صرفاً شبیه‌سازی شد؛ هیچ وجه واقعی جابه‌جا نشد."}
@app.get("/api/v1/orders")
def my_orders(user:m.User=Depends(current_user),db:Session=Depends(get_db)):
    rows=db.scalars(select(m.Order).where(m.Order.user_id==user.id).order_by(m.Order.id.desc())).all()
    return [{"order_number":o.order_number,"status":o.status,"total_rial":o.total_rial,"created_at":o.created_at,"recipient":o.recipient} for o in rows]
@app.post("/api/v1/products/{product_id}/reviews")
def add_review(product_id:int,data:ReviewIn,user:m.User=Depends(current_user),db:Session=Depends(get_db)):
    if not db.get(m.Product,product_id): raise HTTPException(404,"محصول پیدا نشد")
    r=m.Review(product_id=product_id,user_id=user.id,rating=data.rating,body=data.body,is_demo=False); db.add(r)
    try: db.commit()
    except Exception: db.rollback(); raise HTTPException(409,"برای این محصول قبلاً نظر ثبت کرده‌اید")
    return {"id":r.id,"rating":r.rating,"body":r.body,"is_demo":False}
@app.get("/api/v1/admin/dashboard")
def admin_dashboard(_:m.User=Depends(admin_user),db:Session=Depends(get_db)):
    return {"products":db.scalar(select(func.count(m.Product.id))) or 0,"customers":db.scalar(select(func.count(m.User.id)).where(m.User.role=="customer")) or 0,"orders":db.scalar(select(func.count(m.Order.id))) or 0,"demo_revenue_rial":db.scalar(select(func.coalesce(func.sum(m.Order.total_rial),0))) or 0,"low_stock":db.scalar(select(func.count(m.Product.id)).where(m.Product.stock<5)) or 0}
@app.post("/api/v1/admin/products")
def create_product(payload:dict, _:m.User=Depends(admin_user),db:Session=Depends(get_db)):
    required=["sku","name","brand_name","price_rial"]
    if any(not payload.get(k) for k in required): raise HTTPException(422,"فیلدهای ضروری ناقص هستند")
    brand=db.scalar(select(m.Brand).where(m.Brand.name==payload["brand_name"]))
    if not brand: brand=m.Brand(name=payload["brand_name"],slug=payload["brand_name"].lower().replace(' ','-')); db.add(brand); db.flush()
    p=m.Product(sku=payload["sku"],name=payload["name"],brand_id=brand.id,price_rial=int(payload["price_rial"]),volume_ml=int(payload.get("volume_ml",100)),stock=int(payload.get("stock",0)),gender=payload.get("gender","unisex"),family=payload.get("family","Fresh"),description=payload.get("description",""),is_demo=bool(payload.get("is_demo",True)))
    db.add(p); db.commit(); db.refresh(p); return {"id":p.id,"sku":p.sku}
