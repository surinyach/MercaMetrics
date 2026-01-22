from abc import ABC, abstractmethod
from typing import Optional

from entities.store_entity import StoreEntity

class StoreServiceInterface(ABC):
    @abstractmethod
    def create_store(self, name: str) -> StoreEntity:
        """
        Creates a new store into the system
        
        :param name: The name of the store
        :type name: str
        :return: The entity representing the new store
        :rtype: StoreEntity
        """
        pass
        