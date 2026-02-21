from sqlalchemy import Column, Integer, Float, String, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, relationship
from typing import List
from repositories.database import Base
from repositories.models.association_product_grocery_list import products_grocery_lists

class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255), nullable=False)
    current_price = Column(Float)
    store_id = Column(Integer, ForeignKey('stores.id'), nullable=False)
    
    __table_args__ = (
        UniqueConstraint('name', 'store_id', name='SameProductAndStore'),
    )

    # ORM Relationships
    store: Mapped["Store"] = relationship("Store", back_populates="products")
    grocery_lists: Mapped[List["GroceryList"]] = relationship(
        "GroceryList",
        secondary = products_grocery_lists,
        back_populates = "products"
    )