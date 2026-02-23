from dataclasses import dataclass

@dataclass
class ProductEntity:
    name: str
    store: str
    current_price: float
    id: int = None

    # Assure that both product name and product store are always lowercase
    def __post_init__(self):
        if self.name is not None:
            self.name = self.name.lower()
        if self.store is not None:
            self.store = self.store.lower()