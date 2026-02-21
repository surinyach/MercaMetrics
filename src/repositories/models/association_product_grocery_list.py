from sqlalchemy import Table, Column, ForeignKey
from repositories.database import Base

products_grocery_lists = Table(
    "products_grocery_lists",
    Base.metadata,
    Column("product_id", ForeignKey("products.id"), primary_key = True),
    Column("grocery_list_id", ForeignKey("grocery_lists.id"), primary_key=True),
)