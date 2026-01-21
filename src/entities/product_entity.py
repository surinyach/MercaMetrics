from dataclasses import dataclass

@dataclass
class ProductEntity:
    name: str
    store: str
    current_price: float
    id: int = None