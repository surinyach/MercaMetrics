from repositories.interfaces.product_repository_interface import ProductRepositoryInterface
from typing import Optional, List
from sqlalchemy import select, delete, update

from entities.product_entity import ProductEntity
from repositories.models.product_orm import Product
from repositories.models.store_orm import Store

class ProductRepository(ProductRepositoryInterface):
    def __init__(self, session):
        self.session = session

    # Private Auxiliar Methods
    def _convert_list_orm_to_entity(self, products_orm):
        products = []
        for product in products_orm:
            products.append(ProductEntity(
                id = product.id,
                name = product.name,
                store = product.store.name,
                current_price = product.current_price
            ))
        return products
    
    def _convert_orm_to_entity(self, product_orm):
        return ProductEntity(
            name = product_orm.name, 
            store = product_orm.store.name,
            current_price = product_orm.current_price,
            id = product_orm.id
        )

    # Class Methods

    def get_products_by_name(self, product_name: str) -> Optional[List[ProductEntity]]:
        try:
            stmt = select(Product).where(Product.name == product_name)
            products_orm = self.session.execute(stmt).scalars().all()
            if len(products_orm) == 0:
                return None

            return self._convert_list_orm_to_entity(products_orm)
            
        except Exception:
            return None
        
    def get_products_by_store(self, product_store: str) -> Optional[List[ProductEntity]]:
        try:
            stmt = select(Product).where(
                Product.store.has(Store.name == product_store)
            )
            products_orm = self.session.execute(stmt).scalars().all()
            if len(products_orm) == 0:
                return None

            return self._convert_list_orm_to_entity(products_orm)

        except Exception:
            return None
        
    def get_all_products(self) -> Optional[List[ProductEntity]]:
        try:
            stmt = select(Product)
            products_orm = self.session.execute(stmt).scalars().all()
            if len(products_orm) == 0:
                return None
            
            return self._convert_list_orm_to_entity(products_orm)

        except Exception:
            return None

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

            return self._convert_orm_to_entity(product_db)

        except Exception as e:
            self.session.rollback()
            return None
        
    def delete_product(self, product_name: str, product_store: str) -> Optional[ProductEntity]:
        try:
            stmt = delete(Product).where(Product.name == product_name and Product.store == product_store).returning(Product)
            del_product = self.session.execute(stmt).scalars().first()
            if del_product is None:
                self.session.rollback()
                return None
            
            del_product_entity = self._convert_orm_to_entity(del_product)
            self.session.commit()
            return del_product_entity
        
        except Exception:
            self.session.rollback()
            return None
        
    def update_product_name(self, product_name, product_store, new_name):
        try:
            stmt = update(Product).where(
                (Product.name == product_name) & (Product.store.has(Store.name == product_store))
            ).values(name = new_name).returning(Product)
            upd_product = self.session.execute(stmt).scalars().first()

            if upd_product is None:
                self.session.rollback()
                return None
            
            self.session.commit()

            return self._convert_orm_to_entity(upd_product)

        except Exception:
            self.session.rollback()
            return None

    def update_product_store(self, product_name, product_store, new_store):
        try:
            stmt_store_id = select(Store.id).where(Store.name == new_store)
            new_store_id = self.session.execute(stmt_store_id).scalars().first()

            if new_store_id is None:
                self.session.rollback()
                return None

            stmt = update(Product).where(
                (Product.name == product_name) & (Product.store.has(Store.name == product_store))
            ).values(store_id = new_store_id).returning(Product)
            upd_product_orm = self.session.execute(stmt).scalars().first()

            if upd_product_orm is None:
                self.session.rollback()
                return None
            
            self.session.commit()

            return self._convert_orm_to_entity(upd_product_orm)

        except Exception:
            self.session.rollback()
            return None
        
    def update_product_price(self, product_name, product_store, new_price):
        try:
            stmt = update(Product).where(
                (Product.name == product_name) & (Product.store.has(Store.name == product_store))
            ).values(current_price = new_price).returning(Product)
            upd_product_orm = self.session.execute(stmt).scalars().first()

            if upd_product_orm is None:
                self.session.rollback()
                return None
            
            self.session.commit()
            return self._convert_orm_to_entity(upd_product_orm)

        except Exception:
            self.session.rollback()
            return None