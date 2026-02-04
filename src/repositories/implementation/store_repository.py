from repositories.interfaces.store_repository_interface import StoreRepositoryInterface
from typing import Optional, List
from sqlalchemy import select, delete, update

from entities.store_entity import StoreEntity
from repositories.models.store_orm import Store

class StoreRepository(StoreRepositoryInterface):
    def __init__(self, db_session):
        self.db_session = db_session

    def insert_store(self, name: str) -> Optional[StoreEntity]:
        try: 
            store_orm = Store(
                name = name
            )

            self.db_session.add(store_orm)
            self.db_session.commit()
            self.db_session.refresh(store_orm)

            return StoreEntity(
                id = store_orm.id,
                name = store_orm.name
            )
        except Exception:
            self.db_session.rollback()

    def get_store(self, name: str) -> Optional[StoreEntity]:
        try:
            stmt = select(Store).where(Store.name == name)
            store = self.db_session.execute(stmt).scalars().first()
            return StoreEntity(
                id = store.id,
                name = store.name
            )
        except Exception:
            return None
        
    def get_all_stores(self) -> Optional[List[StoreEntity]]:
        try:
            stmt = select(Store)
            stores = self.db_session.execute(stmt).scalars().all()
            stores_entities = []
            
            for store in stores:
                entity = StoreEntity(
                    name = store.name,
                    id = store.id
                )
                stores_entities.append(entity)

            return stores_entities

        except Exception:
            return None
        
    def erase_store(self, name: str) -> Optional[StoreEntity]:
        try:
            stmt = delete(Store).where(Store.name == name).returning(Store)
            del_store_orm = self.db_session.execute(stmt).scalars().first()
 
            if del_store_orm is None:
                self.db_session.rollback()
                return None
            
            del_store = StoreEntity(
                name = del_store_orm.name,
                id = del_store_orm.id
            )
            
            self.db_session.commit()
            return del_store
        
        except Exception:
            self.db_session.rollback()
            return None
        
    def update_store(self, name: str, new_name: str) -> Optional[StoreEntity]:
        try:
            stmt = update(Store).where(Store.name == name).values(name = new_name).returning(Store)
            upt_store = self.db_session.execute(stmt).scalars().first()
            
            if upt_store is None:
                self.db_session.rollback()
                return None

            self.db_session.commit()
            self.db_session.refresh(upt_store)

            return StoreEntity(
                name = upt_store.name,
                id = upt_store.id
            )

        except Exception:
            self.db_session.rollback()
            return None