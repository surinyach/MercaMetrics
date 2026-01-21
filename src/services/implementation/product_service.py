from services.interfaces.product_service_interface import ProductServiceInterface
from repositories.interfaces.product_repository_interface import ProductRepositoryInterface
from typing import Optional, List

from entities.product_entity import ProductEntity

from exceptions.product_exception import ProductNotCreated, ProductParamsError, ProductPriceError

class ProductService(ProductServiceInterface):
     def __init__(self, repository:ProductRepositoryInterface):
          self.repository = repository
     
     def get_products(self, name: Optional[str], store: Optional[str]) -> List[ProductEntity]:
          return

     def create_product(self, name: str, store: str, current_price: float) -> Optional[ProductEntity]:
          if not (name and store):
               raise ProductParamsError
          
          if current_price and current_price < 0:
               raise ProductPriceError
          
          new_product = self.repository.insert_product(
               name = name.lower(),
               store = store.lower(),
               current_price = current_price
          )

          if not new_product:
               raise ProductNotCreated
          
          return ProductEntity(
               name = new_product.name,
               store = new_product.store,
               current_price = new_product.current_price
          )