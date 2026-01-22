from sqlalchemy import Column, Integer, Float, String
from sqlalchemy.orm import relationship
from repositories.database import Base

class Store(Base):
    __tablename__ = "stores"
    id = Column(Integer, primary_key = True, autoincrement = True)
    name = Column(String(255), nullable = False, unique = True)

    # ORM Relationships
    products = relationship('Product', back_populates='store')