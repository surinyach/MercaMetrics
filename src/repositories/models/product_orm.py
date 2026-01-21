from sqlalchemy import Column, Integer, Float, String
from repositories.database import Base

class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255), nullable=False, unique=True)
    current_price = Column(Float)