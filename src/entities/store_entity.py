from dataclasses import dataclass

@dataclass
class StoreEntity:
    name: str
    id: int = None

    # Assure that store name is always lowercase
    def __post_init__(self):
        if self.name is not None:
            self.name = self.name.lower()
    