from abc import ABC, abstractmethod
from typing import List, Optional

from entities.product_entity import ProductEntity

class ProductRepositoryInterface(ABC):
    """
    Interface for product data access.
    """

    @abstractmethod
    def get_products_by_name(self, product_name: str) -> Optional[List[ProductEntity]]:
        """
        Get all the products given a name
        
        :param product_name: The name of the product or products (if duplicated names) to retrieve
        :type product_name: str
        :return: The product or products if found, None otherwise
        :rtype: List[ProductEntity] | None
        """
        pass
    
    @abstractmethod
    def get_products_by_store(self, product_store: str) -> Optional[List[ProductEntity]]:
        """
        Get all the products available in one store
        
        :param product_store: The name of the store where the product is available
        :type product_store: str
        :return: The products available in that store, if any
        :rtype: List[ProductEntity] | None
        """
        pass

    @abstractmethod
    def get_all_products(self) -> Optional[List[ProductEntity]]:
        """Retrieves all stored products in the system

        Returns:
            Optional[List[ProductEntity]]: The products available in the system
        """

    @abstractmethod
    def delete_product(self, product_name: str, product_store: str) -> Optional[ProductEntity]:
        """Deletes the product identified by product name and store name from the system

        Args:
            product_name (str): The name of the product
            product_store (str): The name of the store where the product is available

        Returns:
            Optional[ProductEntity]: The entity representing the deleted product, if it existed
        """

    @abstractmethod
    def update_product_name(self, product_name: str, product_store: str, new_name: str) -> Optional[ProductEntity]:
        """Updates the name the product identified by product_name and product_store with the new given values

        Args:
            product_name (str): The current name of the product
            product_store (str): The current store where the product is available
            new_name (str): the new name of the product

        Returns:
            Optional[ProductEntity]: The entity representing the updated product
        """

    @abstractmethod
    def update_product_store(self, product_name: str, product_store: str, new_store: str) -> Optional[ProductEntity]:
        """Updates the store of the product identified by product_name and product_store with the new given values

        Args:
            product_name (str): The current name of the product
            product_store (str): The current store where the product is available
            new_store (str): the new store where the product is available

        Returns:
            Optional[ProductEntity]: The entity representing the updated product
        """

    @abstractmethod
    def update_product_price(self, product_name: str, product_store: str, new_price: float) -> Optional[ProductEntity]:
        """Updates the current price of the product identified by product_name and product_store with the new given values

        Args:
            product_name (str): The current name of the product
            product_store (str): The current store where the product is available
            new_price (float): the updated price of the 
            duct

        Returns:
            Optional[ProductEntity]: The entity representing the updated product
        """

    @abstractmethod
    def insert_product(self, name: str, store: str, current_price: Optional[float]) -> Optional[ProductEntity]:
        """
        Insert one product into the system persistence
        
        :param name: Name of the product
        :type name: str
        :param store: Name of the store where the product is available
        :type store: str
        :param current_price: current price of the product, if known
        :type current_price: Optional[int]
        :return: The new inserted product if succeded, None otherwise
        :rtype: ProductEntity | None
        """
        pass