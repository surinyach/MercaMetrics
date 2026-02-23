from services.interfaces.grocery_list_service_interface import GroceryListServiceInterface
from repositories.interfaces.grocery_list_repository_interface import GroceryListRepositoryInterface
from typing import List
from datetime import datetime

from exceptions.grocery_list_exception import ProductsNotProvided, GroceryListNotCreated, IdNotProvided, GroceryListNotErased, MissingParameters, GroceryListNotUpdated, GroceryListNotGotten

from entities.grocery_list_entity import GroceryListEntity
from entities.product_entity import ProductEntity

class GroceryListService(GroceryListServiceInterface):
    def __init__(self, repository: GroceryListRepositoryInterface):
        self.repository = repository

    def create_grocery_list(self, products: List[ProductEntity]) -> GroceryListEntity:
        if not products:
            raise ProductsNotProvided
        
        new_grocery_list = self.repository.create_grocery_list(
            products = products
        )
        
        if not new_grocery_list:
            raise GroceryListNotCreated
    
        return new_grocery_list
    
    def delete_grocery_list(self, id):
        if not id:
            raise IdNotProvided

        erased_grocery_list = self.repository.delete_grocery_list(
            id = id
        )

        if not erased_grocery_list:
            raise GroceryListNotErased

        return erased_grocery_list
    
    def update_grocery_list_active(self, id: int, new_active: bool) -> GroceryListEntity:
        if not id:
            raise IdNotProvided
        
        if new_active is None:
            raise MissingParameters
        
        upt_grocery_list = self.repository.update_grocery_list_active(
            id = id,
            new_active = new_active
        )

        if not upt_grocery_list:
            raise GroceryListNotUpdated

        return upt_grocery_list

    def update_grocery_list_products(self, id: int, new_products: List[ProductEntity]) -> GroceryListEntity:
        if not id:
            raise IdNotProvided

        if not new_products:
            raise ProductsNotProvided
        
        upt_grocery_list = self.repository.update_grocery_list_products(
            id = id,
            new_product_list = new_products
        )

        if upt_grocery_list is None:
            raise GroceryListNotUpdated
        
        return upt_grocery_list

    def get_all_grocery_lists(self) -> List[GroceryListEntity]:
        grocery_lists = self.repository.get_all_grocery_lists()
        if grocery_lists is None:
            raise GroceryListNotGotten
        return grocery_lists