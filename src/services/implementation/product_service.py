from services.interfaces.product_service_interface import ProductServiceInterface
from repositories.interfaces.product_repository_interface import ProductRepositoryInterface
from typing import Optional, List

from entities.product_entity import ProductEntity

from exceptions.product_exception import ProductNotCreated, ProductParamsError, ProductPriceError, ProductNotObtainedError, ProductNotUpdatedError, ProductNotDeletedError

class ProductService(ProductServiceInterface):
     def __init__(self, repository:ProductRepositoryInterface):
          self.repository = repository
     
     def create_product(self, name: str, store: str, current_price: float) -> ProductEntity:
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
     
     def get_products_by_name(self, product_name: str) -> List[ProductEntity]:
          if not product_name:
               raise ProductNotObtainedError
          
          products = self.repository.get_products_by_name(
               product_name = product_name.lower()
          )

          if not products:
               raise ProductNotObtainedError
          
          return products
     
     def get_products_by_store(self, product_store: str) -> List[ProductEntity]:
          if not product_store:
               raise ProductNotObtainedError
          
          products = self.repository.get_products_by_store(
               product_store = product_store.lower()
          )

          if not products:
               raise ProductNotObtainedError
          
          return products
     
     def get_all_products(self):
          products = self.repository.get_all_products()

          if not products:
               raise ProductNotObtainedError
          
          return products
     
     def delete_product(self, product_name, product_store):
          product = self.repository.delete_product(
               product_name = product_name,
               product_store = product_store
          )

          if not product:
               raise ProductNotDeletedError

          return product
     
     def update_product_name(self, product_name, product_store, new_name):
          product = self.repository.update_product_name(
               product_name = product_name,
               product_store = product_store,
               new_name = new_name
          )

          if not product:
               raise ProductNotUpdatedError
          
          return product
     
     def update_product_store(self, product_name, product_store, new_store):
          product = self.repository.update_product_store(
               product_name = product_name,
               product_store = product_store,
               new_store = new_store
          )

          if not product:
               raise ProductNotUpdatedError
          
          return product

     def update_product_price(self, product_name, product_store, new_price):
          product = self.repository.update_product_price(
               product_name = product_name,
               product_store = product_store,
               new_price = new_price
          )

          if not product:
               raise ProductNotUpdatedError
          
          return product