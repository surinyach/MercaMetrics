from pydantic import BaseModel
from typing import List

class StoreDTO(BaseModel):
    name: str

class StoreUpdateDTO(BaseModel):
    name: str
    new_name: str

class StoreResponse(BaseModel):
    stores: List[StoreDTO]
    message: str