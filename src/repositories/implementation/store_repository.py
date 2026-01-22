from repositories.interfaces.store_repository_interface import StoreRepositoryInterface
from typing import Optional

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
        except Exception as e:
            self.db_session.rollback()
            return None