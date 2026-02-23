from abc import ABC, abstractmethod
from typing import List, Optional
from datetime import datetime

from entities.grocery_list_entity import GroceryListEntity
from entities.product_entity import ProductEntity

class GroceryListServiceInterface(ABC):
    @abstractmethod
    def create_grocery_list(self, products: List[ProductEntity]) -> GroceryListEntity:
        """Creates a new grocery list, with the current datetime, and the products given by parameter

        Args:
            products (List[ProductEntity]): Initial products of the new grocery list

        Returns:
            GroceryListEntity: The entity representing the new grocery list
        """
    
    @abstractmethod
    def delete_grocery_list(self, id: int) -> GroceryListEntity:
        """Deletes the grocery list identified by id from the system

        Args:
            id (int): The number that identifies the grocery list

        Returns:
            GroceryListEntity: The entity representing the erased grocery list
        """
    
    @abstractmethod
    def update_grocery_list_active(self, id: int, new_active: bool) -> GroceryListEntity:
        """Updates the active value of the specified grocery list

        Args:
            id (int): The number that identifies the grocery list
            new_active (bool): Boolean that indicates whereas the grocery list is active or not

        Returns:
            GroceryListEntity: The entity representing the erased grocery list
        """
    
    def update_grocery_list_products(self, id: int, new_products: List[ProductEntity]) -> GroceryListEntity:
        """Updates the products contained in the grocery list

        Args:
            id (int): The number that identifies the grocery list
            new_products (List[ProductEntity]): The new list of products the grocery list contains

        Returns:
            GroceryListEntity: The entity representing the erased grocery list
        """

    def get_all_grocery_lists(self) -> List[GroceryListEntity]:
        """Retrives all grocery lists stored in the system

        Returns:
            List[GroceryListEntity]: The list of entities that represent the grocery lists
        """