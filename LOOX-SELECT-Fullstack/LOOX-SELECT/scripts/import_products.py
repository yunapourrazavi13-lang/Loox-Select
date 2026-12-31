"""Import verified catalog rows from CSV. No real product data is generated here.
Required columns: sku,name,brand_name,price_rial. Optional: volume_ml,gender,family,
concentration,notes,description,image_url,stock,discount_percent,is_demo.
"""
import csv,sys
from pathlib import Path
from sqlalchemy import select
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"backend"))
from app.database import SessionLocal,Base,engine
from app import models as m
Base.metadata.create_all(engine)
path=Path(sys.argv[1] if len(sys.argv)>1 else "data/products.csv")
if not path.exists(): raise SystemExit(f"CSV not found: {path}")
count=0
with SessionLocal() as db, path.open(encoding="utf-8-sig",newline="") as f:
 for row in csv.DictReader(f):
  required=[row.get("sku"),row.get("name"),row.get("brand_name"),row.get("price_rial")]
  if not all(required): continue
  brand=db.scalar(select(m.Brand).where(m.Brand.name==row["brand_name"]))
  if not brand: brand=m.Brand(name=row["brand_name"],slug=row["brand_name"].lower().replace(" ","-")); db.add(brand); db.flush()
  p=db.scalar(select(m.Product).where(m.Product.sku==row["sku"]))
  values=dict(name=row["name"],brand_id=brand.id,price_rial=int(row["price_rial"]),volume_ml=int(row.get("volume_ml") or 100),gender=row.get("gender") or "unisex",family=row.get("family") or "Fresh",concentration=row.get("concentration") or "Eau de Parfum",notes=row.get("notes") or "",description=row.get("description") or "",image_url=row.get("image_url") or "",stock=int(row.get("stock") or 0),discount_percent=int(row.get("discount_percent") or 0),is_demo=(row.get("is_demo","false").lower()=="true"))
  if p: [setattr(p,k,v) for k,v in values.items()]
  else: db.add(m.Product(sku=row["sku"],**values))
  count+=1
 db.commit()
print(f"Imported/updated {count} rows from {path}. Verify licensing and provenance before publication.")
