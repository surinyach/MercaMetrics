from repositories.interfaces.product_repository_interface import ProductRepositoryInterface
from typing import Optional, List

from entities.product_entity import ProductEntity
from repositories.models.product_orm import Product
from repositories.models.store_orm import Store

class ProductRepository(ProductRepositoryInterface):
    def __init__(self, session):
        self.session = session

    def get_products_by_name(self, product_name: str) -> Optional[List[Product]]:
        return

    def get_products_by_store(self, product_store: str) -> Optional[List[Product]]:
        return
    
    def insert_product(self, name: str, store: str, current_price: Optional[float]) -> Optional[ProductEntity]:
        try:
            store_obj = self.session.query(Store).filter(Store.name == store).one()
            
            product_db = Product(
                name = name,
                current_price = current_price,
                store_id = store_obj.id
            )

            self.session.add(product_db)
            self.session.commit()
            self.session.refresh(product_db)

            return ProductEntity(
                id = product_db.id,
                name = product_db.name,
                store = store,
                current_price = product_db.current_price
            )

        except Exception as e:
            self.session.rollback()
            return None