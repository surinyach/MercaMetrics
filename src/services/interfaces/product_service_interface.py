from abc import ABC, abstractmethod
from typing import List, Optional

from entities.product_entity import ProductEntity

class ProductServiceInterface(ABC):
    @abstractmethod
    def create_product(self, name: str, store: str, current_price: Optional[float]) -> ProductEntity:
        """
        Store a new product into the system
        
        :param name: Name of the product
        :type name: str
        :param store: Name of the store where the product is available
        :type store: str
        :param current_price: Current price of the product, if known
        :type current_price: Optional[float]
        :return: The new created object
        :rtype: Optional[ProductEntity]
        """
        pass

    @abstractmethod
    def get_products_by_name(self, product_name: str) -> List[ProductEntity]:
        """Retrieves all the products stored with the parameter name

        Args:
            product_name (str): The name of the product

        Returns:
            Optional[List[ProductEntity]]: The list of the products obtained
        """

    @abstractmethod
    def get_products_by_store(self, product_store: str) -> List[ProductEntity]:
        """Retrives all the products available in the specified store
        Args:
            product_store (str): The store where the products are available

        Returns:
            List[ProductEntity]: The list of products obtained
        """

    @abstractmethod
    def get_all_products(self) -> List[ProductEntity]:
        """Retrieves all the products stored in the system

        Returns:
            List[ProductEntity]: The list of products obtained
        """

    @abstractmethod
    def delete_product(self, product_name: str, product_store: str) -> ProductEntity:
        """Deletes from the system the product identified by product_name and product_store

        Args:
            product_name (str): The name of the product
            product_store (str): The name of the store where the product is available

        Returns:
            ProductEntity: The entity representing the deleted product
        """
    
    @abstractmethod
    def update_product_name(self, product_name: str, product_store: str, new_name: str) -> ProductEntity:
        """Updates the name of the product identified by product_name and product_store

        Args:
            product_name (str): current name of the product
            product_store (str): current name of the store where the product is available
            new_name (str): new name of the product

        Returns:
            ProductEntity: The entity representing the updated product
        """

    @abstractmethod
    def update_product_store(self, product_name: str, product_store: str, new_store: str) -> ProductEntity:
        """Updates the store of the product identified by product_name and product_store

        Args:
            product_name (str): current name of the product
            product_store (str): current name of the store where the product is available
            new_store (str): new name of the store where the product will be available

        Returns:
            ProductEntity: The entity representing the updated product
        """

    @abstractmethod
    def update_product_price(self, product_name: str, product_store: str, new_price: float) -> ProductEntity:
        """Updates the price of the product identified by product_name and product_store

        Args:
            product_name (str): current name of the product
            product_store (str): current name of the store where the product is available
            new_price (float): new price of the product

        Returns:
            ProductEntity: The entity representing the updated product
        """