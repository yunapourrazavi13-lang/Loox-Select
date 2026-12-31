from pydantic import BaseModel, EmailStr, Field, ConfigDict
from typing import Optional
class RegisterIn(BaseModel): email: EmailStr; full_name: str=Field(min_length=2,max_length=160); password: str=Field(min_length=8,max_length=128)
class LoginIn(BaseModel): email: EmailStr; password: str
class ProductOut(BaseModel):
    model_config=ConfigDict(from_attributes=True)
    id:int; sku:str; name:str; brand_id:int; volume_ml:int; concentration:str; gender:str; family:str; notes:str; description:str; image_url:str; price_rial:int; discount_percent:int; stock:int; is_demo:bool
class CartLine(BaseModel): product_id:int; quantity:int=Field(ge=1,le=20)
class CheckoutIn(BaseModel): items:list[CartLine]; recipient:str; phone:str; address:str; delivery_date:str=""; delivery_window:str=""
class TopUpIn(BaseModel): amount_rial:int=Field(gt=0,le=500_000_000)
class ReviewIn(BaseModel): rating:int=Field(ge=1,le=5); body:str=Field(min_length=5,max_length=2000)
