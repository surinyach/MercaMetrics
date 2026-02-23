from pydantic import BaseModel
from api.dto.product_dto import ProductDTO

from typing import List
from datetime import datetime

class GroceryListDTO(BaseModel):
    id: int
    active: bool = True
    date: datetime
    products: List[ProductDTO]

class CreateGroceryListDTO(BaseModel):
    products: List[ProductDTO]

class IdGroceryListDTO(BaseModel):
    id: int

class UpdateActiveGroceryListDTO(BaseModel):
    id: int
    new_active: bool

class UpdateProductsGroceryListDTO(BaseModel):
    id: int
    new_products: List[ProductDTO]

class GroceryListResponse(BaseModel):
    grocery_lists: List[GroceryListDTO]
    message: str