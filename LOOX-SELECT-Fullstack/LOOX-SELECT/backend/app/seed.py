from sqlalchemy import select
from .database import SessionLocal, Base, engine
from . import models as m
Base.metadata.create_all(engine)
brands=["LOOX Atelier","Maison Demo","Scent Studio","Amber Lab"]
families=["Fresh","Woody","Floral","Amber","Citrus","Aquatic","Spicy","Gourmand","Leather","Musky","Aromatic","Chypre"]
with SessionLocal() as db:
    for b in brands:
        if not db.scalar(select(m.Brand).where(m.Brand.name==b)): db.add(m.Brand(name=b,slug=b.lower().replace(' ','-')))
    db.commit()
    for i in range(1,25):
        sku=f"DEMO-{i:04d}"
        if db.scalar(select(m.Product).where(m.Product.sku==sku)): continue
        brand=db.scalar(select(m.Brand).where(m.Brand.name==brands[(i-1)%len(brands)]))
        db.add(m.Product(sku=sku,name=f"Atelier Fragrance {i:03d} — Demo Edition",brand_id=brand.id,volume_ml=[30,50,75,100,150][i%5],gender=["men","women","unisex"][i%3],family=families[(i-1)%len(families)],notes="نت‌های نمونه؛ برای نمایش ساختار کاتالوگ",description="این محصول کاملاً آزمایشی است و هویت یا مشخصات یک عطر واقعی را ادعا نمی‌کند.",price_rial=25000000+i*1750000,discount_percent=(i%4)*5,stock=4+i%20,is_demo=True))
    db.commit()
    print("Seeded demo catalog. All records are explicitly marked as demo.")
