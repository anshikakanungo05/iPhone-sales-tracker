from pydantic import BaseModel
from datetime import date
from decimal import Decimal
from typing import Optional


class SaleCreate(BaseModel):
    customer_name: str
    phone_model: str
    color: str
    storage_gb: int
    price: Decimal
    sale_date: date
    store_location: str


class SaleUpdate(BaseModel):
    customer_name: str
    phone_model: str
    color: str
    storage_gb: int
    price: Decimal
    sale_date: date
    store_location: str


class SaleResponse(BaseModel):
    id: int
    customer_name: str
    phone_model: str
    color: str
    storage_gb: int
    price: Decimal
    sale_date: date
    store_location: str
    created_at: Optional[str] = None