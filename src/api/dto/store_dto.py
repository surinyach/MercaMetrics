from pydantic import BaseModel
from entities.store_entity import StoreEntity

class StoreDTO(BaseModel):
    name: str

class StoreResponse(BaseModel):
    store: StoreEntity
    message: str