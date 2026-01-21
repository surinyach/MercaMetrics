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