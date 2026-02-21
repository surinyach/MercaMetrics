from dataclasses import dataclass
from datetime import datetime
from typing import List

from entities.product_entity import ProductEntity

@dataclass
class GroceryListEntity:
    date: datetime
    products: List[ProductEntity]
    active: bool = True
    id: int = None