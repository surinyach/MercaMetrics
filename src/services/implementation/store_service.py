from services.interfaces.store_service_interface import StoreServiceInterface
from repositories.interfaces.store_repository_interface import StoreRepositoryInterface

from typing import List

from entities.store_entity import StoreEntity
from exceptions.store_exception import StoreNotNameError, StoreNotCreatedError, StoreNotFoundError, StoreNotDeletedError, StoreNotUpdatedError

class StoreService(StoreServiceInterface):
    def __init__(self, repository: StoreRepositoryInterface):
        self.repository = repository

    def create_store(self, name: str) -> StoreEntity:
        if not name:
            raise StoreNotNameError
        
        new_store = self.repository.insert_store(name.lower())

        if not new_store:
            raise StoreNotCreatedError
        
        return StoreEntity(
            name = new_store.name
        )

    def get_store_by_name(self, name: str) -> StoreEntity:
        store = self.repository.get_store(name.lower())
        
        if not store:
            raise StoreNotFoundError
        
        return StoreEntity(
            name = store.name
        )
    
    def get_all_stores(self) -> List[StoreEntity]:
        stores = self.repository.get_all_stores()

        if not stores:
            raise StoreNotFoundError
        
        stores_api = []
        for store in stores:
            stores_api.append(StoreEntity(
                name = store.name
            ))
        return stores_api
    
    def delete_store(self, name: str) -> StoreEntity:
        del_store = self.repository.erase_store(name = name.lower())
        if del_store is None:
            raise StoreNotDeletedError
        return StoreEntity(
            name = del_store.name
        )

    def update_store(self, name: str, new_name: str) -> StoreEntity:
        upd_store = self.repository.update_store(name = name.lower(), new_name = new_name.lower())
        if upd_store is None:
            raise StoreNotUpdatedError
        return StoreEntity(
            name = upd_store.name
        )