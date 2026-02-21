from sqlalchemy import Column, Integer, DateTime, Boolean
from sqlalchemy.orm import Mapped,relationship
from typing import List

from datetime import datetime
from repositories.database import Base
from repositories.models.association_product_grocery_list import products_grocery_lists

class GroceryList(Base):
    __tablename__ = "grocery_lists"
    id = Column(Integer, primary_key=True, autoincrement = True)
    date = Column(DateTime, nullable=False, default = datetime.now)
    active = Column(Boolean, nullable=False, default = True)

    # ORM Relationships
    products: Mapped[List["Product"]] = relationship(
        'Product', 
        secondary = products_grocery_lists,
        back_populates = 'grocery_lists'
    )