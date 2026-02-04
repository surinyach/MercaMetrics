from abc import ABC, abstractmethod
from typing import List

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
        
    @abstractmethod
    def get_store_by_name(self, name:str) -> StoreEntity:
        """Gets the store identified by the given name

        Args:
            name (str): The name of the store

        Returns:
            StoreEntity: The entity representing the new store
        """

    @abstractmethod
    def get_all_stores(self) -> List[StoreEntity]:
        """Gets all stores stored in the system

        Returns:
            List[StoreEntity]: A list containing all stores entities
        """

    @abstractmethod
    def delete_store(self, name: str) -> StoreEntity:
        """Deletes the store identified by name

        Returns:
            StoreEntity: The store entity representation of the recent deleted store
        """

    @abstractmethod
    def update_store(self, name: str, new_name: str) -> StoreEntity:
        """Updates the store identified by name replacing name with new_name

        Args:
            name (str): The current name of the store
            new_name (str): The new name of the store

        Returns:
            StoreEntity: The store entity representation of the updated instance
        """