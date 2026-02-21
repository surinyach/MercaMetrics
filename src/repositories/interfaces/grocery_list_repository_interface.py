from abc import ABC, abstractmethod
from typing import List, Optional
from datetime import datetime

from entities.grocery_list_entity import GroceryListEntity
from entities.product_entity import ProductEntity

class GroceryListRepositoryInterface(ABC):
    """
    Interface for grocery list data access.
    """

    # Setters

    @abstractmethod
    def create_grocery_list(self, products: List[ProductEntity]) -> Optional[GroceryListEntity]:
        """Creates a new active grocery list, with the current datetime, and the products given

        Args:
            products (List[ProductEntity]): Initial products of the new grocery list

        Returns:
            Optional[GroceryListEntity]: The entity representing the new grocery list, None if error
        """
    
    # Delete

    @abstractmethod
    def delete_grocery_list(self, id: int) -> Optional[GroceryListEntity]:
        """Deletes the grocery list identified by id

        Args:
            id (int): The number that identifies the grocery list

        Returns:
            Optional[GroceryListEntity]: The entity representing the new grocery list, None if error
        """

    # Updates

    @abstractmethod
    def update_grocery_list_active(self, id: int, new_active: bool) -> Optional[GroceryListEntity]:
        """Updates the active value of the grocery list to the one recieved as parameter

        Args:
            id (int): The number that identifies the grocery list
            new_active (bool): The boolean that indicates whereas the grocery list is acitve or not

        Returns:
            Optional[GroceryListEntity]: The entity representing the new grocery list, None if error
        """
    
    @abstractmethod
    def update_grocery_list_products(self, id: int, new_product_list: List[ProductEntity]) -> Optional[GroceryListEntity]:
        """Updates the current product list of the given grocery list

        Args:
            id (int): The number that identifies the grocery list
            new_product_list (List[ProductEntity]): The new list of products that the grocery list contains

        Returns:
            Optional[GroceryListEntity]: The entity representing the updated grocery list, None if error
        """

    # Getters

    @abstractmethod
    def get_all_grocery_lists(self) -> Optional[List[GroceryListEntity]]:
        """Retrieves all grocery lists stored in the system, both active and non-active

        Returns:
            Optional[List[GroceryListEntity]]: The list of entities representing the grocery lists, None if error
        """

    @abstractmethod
    def get_grocery_lists_by_date(self, date: datetime) -> Optional[List[GroceryListEntity]]:
        """Retrieves the grocery lists in the system stored in the datetime timestamp

        Args:
            date (datetime): The date where the desired lists where issued

        Returns:
            Optional[List[GroceryListEntity]]: The list of entities representing the grocery lists, None if error
        """