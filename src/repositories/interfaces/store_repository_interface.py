from abc import ABC, abstractmethod
from typing import Optional, List

from entities.store_entity import StoreEntity

class StoreRepositoryInterface(ABC):
    """
    Interface for store data access.
    """

    @abstractmethod
    def insert_store(self, name: str) -> Optional[StoreEntity]:
        """
        Insert one new store into the system
        
        :param name: Name of the store
        :type name: str
        :return: The new store if succeded, None otherwise
        :rtype: StoreEntity | None
        """
        pass

