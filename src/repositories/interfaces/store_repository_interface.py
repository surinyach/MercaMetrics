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

    @abstractmethod
    def get_store(self, name: str) -> Optional[StoreEntity]:
        """Get the store with the corresponding name, if it exists

        Args:
            name (str): The name of the store

        Returns:
            Optional[StoreEntity]: The store with the parameter name, if any
        """
    
    @abstractmethod
    def get_all_stores(self) -> Optional[List[StoreEntity]]:
        """get all the stores in the system

        Returns:
            Optional[List[StoreEntity]]: All the stores in the system, if any
        """

    @abstractmethod
    def erase_store(self, name: str) -> Optional[StoreEntity]:
        """Erases from the system the store represented with the given name, if it exists

        Args:
            name (str): The name of the store

        Returns:
            Optional[StoreEntity]: The store erased, if it existed
        """

    @abstractmethod
    def update_store(self, name: str, new_name: str) -> Optional[StoreEntity]:
        """Changes the name of the store identified by name to the new name

        Args:
            name (str): current name of the store
            new_name (str): new name of the store

        Returns:
            Optional[StoreEntity]: The entity representing the updated store
        """