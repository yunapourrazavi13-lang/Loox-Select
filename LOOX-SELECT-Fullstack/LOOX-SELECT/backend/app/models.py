from datetime import datetime, timezone
from sqlalchemy import String, Integer, BigInteger, Boolean, DateTime, ForeignKey, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .database import Base

def utcnow(): return datetime.now(timezone.utc)
class User(Base):
    __tablename__="users"
    id: Mapped[int]=mapped_column(primary_key=True)
    email: Mapped[str]=mapped_column(String(255), unique=True, index=True)
    full_name: Mapped[str]=mapped_column(String(160))
    password_hash: Mapped[str]=mapped_column(String(255))
    role: Mapped[str]=mapped_column(String(20), default="customer")
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True), default=utcnow)
    wallet: Mapped['Wallet']=relationship(back_populates="user", uselist=False, cascade="all, delete-orphan")
class Brand(Base):
    __tablename__="brands"
    id: Mapped[int]=mapped_column(primary_key=True)
    name: Mapped[str]=mapped_column(String(120), unique=True, index=True)
    slug: Mapped[str]=mapped_column(String(140), unique=True)
class Product(Base):
    __tablename__="products"
    id: Mapped[int]=mapped_column(primary_key=True)
    sku: Mapped[str]=mapped_column(String(64), unique=True, index=True)
    name: Mapped[str]=mapped_column(String(220), index=True)
    brand_id: Mapped[int]=mapped_column(ForeignKey("brands.id"))
    brand: Mapped[Brand]=relationship()
    volume_ml: Mapped[int]=mapped_column(Integer, default=100)
    concentration: Mapped[str]=mapped_column(String(40), default="Eau de Parfum")
    gender: Mapped[str]=mapped_column(String(20), default="unisex", index=True)
    family: Mapped[str]=mapped_column(String(80), default="Fresh", index=True)
    notes: Mapped[str]=mapped_column(Text, default="")
    description: Mapped[str]=mapped_column(Text, default="")
    image_url: Mapped[str]=mapped_column(String(600), default="")
    price_rial: Mapped[int]=mapped_column(BigInteger)
    discount_percent: Mapped[int]=mapped_column(Integer, default=0)
    stock: Mapped[int]=mapped_column(Integer, default=0)
    is_demo: Mapped[bool]=mapped_column(Boolean, default=True)
    is_active: Mapped[bool]=mapped_column(Boolean, default=True)
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True), default=utcnow)
class Wallet(Base):
    __tablename__="wallets"
    id: Mapped[int]=mapped_column(primary_key=True)
    user_id: Mapped[int]=mapped_column(ForeignKey("users.id"), unique=True)
    balance_rial: Mapped[int]=mapped_column(BigInteger, default=0)
    user: Mapped[User]=relationship(back_populates="wallet")
class WalletTransaction(Base):
    __tablename__="wallet_transactions"
    id: Mapped[int]=mapped_column(primary_key=True)
    wallet_id: Mapped[int]=mapped_column(ForeignKey("wallets.id"), index=True)
    amount_rial: Mapped[int]=mapped_column(BigInteger)
    kind: Mapped[str]=mapped_column(String(20))
    reference: Mapped[str]=mapped_column(String(80), unique=True)
    description: Mapped[str]=mapped_column(String(250), default="")
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True), default=utcnow)
class Order(Base):
    __tablename__="orders"
    id: Mapped[int]=mapped_column(primary_key=True)
    order_number: Mapped[str]=mapped_column(String(40), unique=True, index=True)
    user_id: Mapped[int]=mapped_column(ForeignKey("users.id"), index=True)
    status: Mapped[str]=mapped_column(String(30), default="paid")
    total_rial: Mapped[int]=mapped_column(BigInteger)
    recipient: Mapped[str]=mapped_column(String(160))
    phone: Mapped[str]=mapped_column(String(20))
    address: Mapped[str]=mapped_column(Text)
    delivery_date: Mapped[str]=mapped_column(String(10), default="")
    delivery_window: Mapped[str]=mapped_column(String(20), default="")
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True), default=utcnow)
    items: Mapped[list['OrderItem']]=relationship(cascade="all, delete-orphan")
class OrderItem(Base):
    __tablename__="order_items"
    id: Mapped[int]=mapped_column(primary_key=True)
    order_id: Mapped[int]=mapped_column(ForeignKey("orders.id"))
    product_id: Mapped[int]=mapped_column(ForeignKey("products.id"))
    product_name: Mapped[str]=mapped_column(String(220))
    volume_ml: Mapped[int]=mapped_column(Integer)
    quantity: Mapped[int]=mapped_column(Integer)
    unit_price_rial: Mapped[int]=mapped_column(BigInteger)
class Review(Base):
    __tablename__="reviews"
    id: Mapped[int]=mapped_column(primary_key=True)
    product_id: Mapped[int]=mapped_column(ForeignKey("products.id"), index=True)
    user_id: Mapped[int]=mapped_column(ForeignKey("users.id"))
    rating: Mapped[int]=mapped_column(Integer)
    body: Mapped[str]=mapped_column(Text)
    is_demo: Mapped[bool]=mapped_column(Boolean, default=False)
    created_at: Mapped[datetime]=mapped_column(DateTime(timezone=True), default=utcnow)
    __table_args__=(UniqueConstraint("product_id","user_id",name="uq_review_user_product"),)
