from abc import ABC, abstractmethod
from typing import List, Optional

from entities.product_entity import ProductEntity

class ProductServiceInterface(ABC):
    @abstractmethod
    def get_products(self, name: Optional[str], store: Optional[str]) -> List[ProductEntity]:
        """
        Get products stored in the system

        :param name: Name of the product
        :type name: Optional[str]
        :param store: Name of the store where the product is available
        :type store: Optional[str]
        :return: List of products that satisfy the filter condition, if any
        :rtype: List[ProductDTO]
        """
        pass
    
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