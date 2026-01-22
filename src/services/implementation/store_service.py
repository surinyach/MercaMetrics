from services.interfaces.store_service_interface import StoreServiceInterface
from repositories.interfaces.store_repository_interface import StoreRepositoryInterface

from entities.store_entity import StoreEntity
from exceptions.store_exception import StoreNotNameError, StoreNotCreatedError

class StoreService(StoreServiceInterface):
    def __init__(self, repository: StoreRepositoryInterface):
        self.repository = repository

    def create_store(self, name: str) -> StoreEntity:
        if not name:
            raise StoreNotNameError
        
        new_store = self.repository.insert_store(name)

        if not new_store:
            raise StoreNotCreatedError
        
        return StoreEntity(
            name = new_store.name
        )