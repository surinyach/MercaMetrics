from repositories.interfaces.grocery_list_repository_interface import GroceryListRepositoryInterface
from typing import Optional, List
from sqlalchemy import delete, select, update, or_
from datetime import datetime

from entities.grocery_list_entity import GroceryListEntity
from entities.product_entity import ProductEntity

from repositories.models.grocery_list_orm import GroceryList
from repositories.models.product_orm import Product
from repositories.models.store_orm import Store

class GroceryListRepository(GroceryListRepositoryInterface):
    def __init__(self, db_session):
            self.db_session = db_session
    
    # Auxiliar methods
    def _get_product_orm(self, product_entity: ProductEntity) -> Product:
        stmt = select(Product).where(
            (Product.name == product_entity.name) & (Product.store.has(Store.name == product_entity.store))
        )
        product_orm = self.db_session.execute(stmt).scalars().first()
        return product_orm

    def _get_products_orm(self, products_entity: List[ProductEntity]) -> List[Product]:
        products_orm = []
        for prod in products_entity:
            product_orm = self._get_product_orm(prod)
            products_orm.append(product_orm)
        return products_orm
    
    def _get_products_entities(self, products_orm: List[Product]) -> List[ProductEntity]:
        product_entities = []
        for prod in products_orm:
            product_entities.append(ProductEntity(
                name = prod.name,
                store = prod.store.name,
                current_price = prod.current_price,
                id = prod.id
            ))
        return product_entities

    def _list_orm_to_list_entity(self, list_orm: List[GroceryList]) -> List[GroceryListEntity]:
        grocery_list_entities = []
        for list in list_orm:
            grocery_list_entities.append(GroceryListEntity(
                id = list.id,
                date = list.date,
                products = self._get_products_entities(
                    list.products
                ),
                active = list.active
            ))
        return grocery_list_entities

    # Class methods

    def create_grocery_list(self, products: List[ProductEntity]) -> Optional[GroceryList]:
        try:
            products_orm = self._get_products_orm(products)

            grocery_list_orm = GroceryList(
                products = products_orm
            )

            self.db_session.add(grocery_list_orm)
            self.db_session.commit()
            self.db_session.refresh(grocery_list_orm)

            return GroceryListEntity(
                id = grocery_list_orm.id,
                date = grocery_list_orm.date,
                products = self._get_products_entities(
                    grocery_list_orm.products
                ),
                active = grocery_list_orm.active
            )
        except Exception:
            self.db_session.rollback()

    def delete_grocery_list(self, id) -> Optional[GroceryList]:
        try:
            stmt = delete(GroceryList).where(GroceryList.id == id).returning(GroceryList)
            del_grocery_list_orm = self.db_session.execute(stmt).scalars().first()

            if del_grocery_list_orm is None:
                self.db_session.rollback()
                return None
        
            del_grocery_list = GroceryListEntity(
                id = del_grocery_list_orm.id,
                date = del_grocery_list_orm.date,
                products = self._get_products_entities(
                    del_grocery_list_orm.products
                ),
                active = del_grocery_list_orm.active
            )
        
            self.db_session.commit()
            return del_grocery_list
        
        except Exception:
             self.db_session.rollback()
             return None
        
    def update_grocery_list_active(self, id: int, new_active: bool) -> Optional[GroceryList]:
        try:
            stmt = update(GroceryList).where(GroceryList.id == id).values(active = new_active).returning(GroceryList)
            upt_grocery_list = self.db_session.execute(stmt).scalars().first()

            if upt_grocery_list is None:
                self.db_session.rollback()
                return None
            
            self.db_session.commit()
            self.db_session.refresh(upt_grocery_list)
      
            return GroceryListEntity(
                id = upt_grocery_list.id,
                date = upt_grocery_list.date,
                products = self._get_products_entities(
                    upt_grocery_list.products
                ),
                active = upt_grocery_list.active
            )
            
        except Exception:
             self.db_session.rollback()
             return None
        
    def update_grocery_list_products(self, id, new_product_list):
        try:
            new_product_list_orm = self._get_products_orm(new_product_list)
            stmt = select(GroceryList).where(GroceryList.id == id)
            upt_grocery_list = self.db_session.execute(stmt).scalars().first()

            if upt_grocery_list is None:
                self.db_session.rollback()
                return None

            upt_grocery_list.products = new_product_list_orm
           
            self.db_session.commit()
            self.db_session.refresh(upt_grocery_list)
    
            return GroceryListEntity(
                id = upt_grocery_list.id, 
                date = upt_grocery_list.date,
                products = self._get_products_entities(
                    upt_grocery_list.products
                ),
                active = upt_grocery_list.active
            )
        
        except Exception:
            self.db_session.rollback()
            return None
        
    def get_all_grocery_lists(self) -> Optional[List[GroceryListEntity]]:
        try:
            stmt = select(GroceryList)
            grocery_lists = self.db_session.execute(stmt).scalars().all()
            return self._list_orm_to_list_entity(grocery_lists)
        except Exception:
            return None
        
    def get_grocery_lists_by_date(self, date: datetime) -> Optional[List[GroceryListEntity]]:
        try:
            stmt = select(GroceryList).where(GroceryList.date == date)
            grocery_lists = self.db_session.execute(stmt).scalars().all()
            return self._list_orm_to_list_entity(grocery_lists)
        except Exception:
            return None