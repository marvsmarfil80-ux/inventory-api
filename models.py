from pydantic import BaseModel, Field
from typing import Optional

class Category(BaseModel):
    id: int
    name: str
    description: Optional[str] = None

class CategoryCreate(BaseModel):
    name: str
    description: Optional[str] = None

class Product(BaseModel):
    id: int
    name: str
    category_id: int
    price: float = Field(gt=0)
    quantity: int = Field(ge=0)
    low_stock_threshold: int = Field(ge=0, default=5)

class ProductCreate(BaseModel):
    name:str
    category_id:int
    price: float = Field(gt=0)
    quantity: int = Field(ge=0)
    low_stock_threshold: int = 5

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    category_id: Optional[int] = None
    price: Optional[float] = None
    quantity: Optional[int] = None
    low_stock_threshold: Optional[int] = None

class StockAdjust(BaseModel):
    change: int


