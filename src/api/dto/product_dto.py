from pydantic import BaseModel
from entities.product_entity import ProductEntity
from typing import List

class ProductDTO(BaseModel):
    name: str = None
    store: str = None
    current_price: float = None

class DeleteProductDTO(BaseModel):
    name: str
    store: str

class UpdateProductNameDTO(BaseModel):
    name: str
    store: str
    new_name: str

class UpdateProductStoreDTO(BaseModel):
    name: str
    store: str
    new_store: str

class UpdateProductPriceDTO(BaseModel):
    name: str
    store: str
    new_price: float

class CreateProductDTO(BaseModel):
    name: str
    store: str
    current_price: float

class GetProductByStoreDTO(BaseModel):
    store: str

class GetProductByNameDTO(BaseModel):
    name: str
    
class ProductResponse(BaseModel):
    products: List[ProductDTO]
    message: str    
