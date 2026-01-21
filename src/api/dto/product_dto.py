from pydantic import BaseModel
from entities.product_entity import ProductEntity

class ProductDTO(BaseModel):
    name: str
    store: str
    current_price: float

class ProductResponse(BaseModel):
    product: ProductEntity
    message: str    
