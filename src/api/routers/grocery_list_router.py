from fastapi import APIRouter, Depends
from api.dto.product_dto import ProductDTO
from api.dto.grocery_list_dto import GroceryListDTO, GroceryListResponse, IdGroceryListDTO, UpdateActiveGroceryListDTO, UpdateProductsGroceryListDTO, CreateGroceryListDTO

from entities.grocery_list_entity import GroceryListEntity
from entities.product_entity import ProductEntity

from typing import List
from datetime import datetime

from factories.grocery_list_factory import get_grocery_list_service

grocery_list_router = APIRouter()

# Auxiliar Methods
def _list_product_dto_to_list_product_entity(products_dto: List[ProductDTO]) -> List[ProductEntity]:
    products_entities = []
    for prod in products_dto:
        products_entities.append(ProductEntity(
        name = prod.name,
        store = prod.store,
        current_price = prod.current_price
        ))
    return products_entities

def _list_product_entity_to_list_product_dto(products_entites: List[ProductEntity]) -> List[ProductDTO]:
    products_dto = []
    for prod in products_entites:
        products_dto.append(ProductDTO(
            name = prod.name, 
            store = prod.store,
            current_price = prod.current_price
        ))
    return products_dto

def _list_grocery_list_entity_to_list_grocery_list_dto(grocery_list_entities: List[GroceryListEntity]) -> List[GroceryListDTO]:
    grocery_list_dto = []
    for grocery_list in grocery_list_entities:
        grocery_list_dto.append(GroceryListDTO(
            id = grocery_list.id,
            active = grocery_list.active,
            products = _list_product_entity_to_list_product_dto(grocery_list.products),
            date = grocery_list.date
        ))
    return grocery_list_dto

# API Endpoints
@grocery_list_router.post("/create_grocery_list", tags=["grocery_list"], response_model=GroceryListResponse)
def create_grocery_list(grocery_list: CreateGroceryListDTO, grocery_list_factory = Depends(get_grocery_list_service)):
    n_grocery_list = grocery_list_factory.service.create_grocery_list(
        products = _list_product_dto_to_list_product_entity(grocery_list.products)
    )
    return GroceryListResponse(
        grocery_lists = [GroceryListDTO(
            id = n_grocery_list.id,
            active = n_grocery_list.active,
            products = _list_product_entity_to_list_product_dto(n_grocery_list.products),
            date = n_grocery_list.date
        )],
        message = "Lista de la compra creada satisfactoriamente"
    )

@grocery_list_router.post("/delete_grocery_list", tags=["grocery_list"], response_model=GroceryListResponse)
def delete_grocery_list(grocery_list: IdGroceryListDTO, grocery_list_factory = Depends(get_grocery_list_service)):
    del_grocery_list = grocery_list_factory.service.delete_grocery_list(
        id = grocery_list.id
    )
    return GroceryListResponse(
        grocery_lists = [GroceryListDTO(
            id = del_grocery_list.id,
            active = del_grocery_list.active,
            products = _list_product_entity_to_list_product_dto(del_grocery_list.products),
            date = del_grocery_list.date
        )],
        message = "Lista de la compra borrada satisfactoriamente"
    )

@grocery_list_router.post("/update_grocery_list_active", tags=["grocery_list_router"], response_model=GroceryListResponse)
def update_grocery_list_active(grocery_list: UpdateActiveGroceryListDTO, grocery_list_factory = Depends(get_grocery_list_service)):
    upt_grocery_list = grocery_list_factory.service.update_grocery_list_active(
        id = grocery_list.id,
        new_active = grocery_list.new_active
    )
    return GroceryListResponse(
        grocery_lists=[GroceryListDTO(
            id = upt_grocery_list.id,
            active = upt_grocery_list.active,
            products = _list_product_entity_to_list_product_dto(upt_grocery_list.products),
            date = upt_grocery_list.date
        )],
        message = "El estado de la lista de la compra se ha actualizado satisfactoriamente"
    )

@grocery_list_router.post("/update_grocery_list_products", tags=["grocery_list"], response_model=GroceryListResponse)
def update_grocery_list_products(grocery_list: UpdateProductsGroceryListDTO, grocery_list_factory = Depends(get_grocery_list_service)):
    upt_grocery_list = grocery_list_factory.service.update_grocery_list_products(
        id = grocery_list.id,
        new_products = _list_product_dto_to_list_product_entity(grocery_list.new_products)
    )
    return GroceryListResponse(
        grocery_lists=[GroceryListDTO(
            id = upt_grocery_list.id,
            active = upt_grocery_list.active,
            products = _list_product_entity_to_list_product_dto(upt_grocery_list.products),
            date = upt_grocery_list.date
        )],
        message = "Los productos de la lista de la compra se han actualizado satisfactoriamente"
    )

@grocery_list_router.get("/get_all_grocery_lists", tags=["grocery_list"], response_model=GroceryListResponse)
def get_all_grocery_lists(grocery_list_factory = Depends(get_grocery_list_service)):
    grocery_lists = grocery_list_factory.service.get_all_grocery_lists()
    return GroceryListResponse(
        grocery_lists = _list_grocery_list_entity_to_list_grocery_list_dto(grocery_lists),
        message = "Listas de la compra obtenidas satisfactoriamente"
    )