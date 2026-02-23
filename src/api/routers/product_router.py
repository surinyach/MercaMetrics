from fastapi import APIRouter, Depends
from api.dto.product_dto import CreateProductDTO, GetProductByNameDTO, GetProductByStoreDTO, UpdateProductNameDTO, UpdateProductStoreDTO, UpdateProductPriceDTO, DeleteProductDTO, ProductDTO, ProductResponse
from entities.product_entity import ProductEntity

from typing import List

from factories.product_factory import get_product_service

product_router = APIRouter()

# Auxiliar Methods
def _list_product_entity_to_product_dto(products: List[ProductEntity]):
    products_dto = []
    for product in products:
        products_dto.append(ProductDTO(
            name = product.name,
            store = product.store,
            current_price = product.current_price
        ))
    return products_dto

# API Endpoints
@product_router.post("/create_product", tags=["product"], response_model=ProductResponse)
def create_product(product: CreateProductDTO, product_factory = Depends(get_product_service)):
    n_product =  product_factory.service.create_product(
        name = product.name,
        store = product.store,
        current_price = product.current_price
    )
    return ProductResponse(
        products = [ProductDTO(
            name = n_product.name,
            store = n_product.store,
            current_price = n_product.current_price
        )],
        message = "Producto creado satisfactoriamente"
    )

@product_router.post("/get_products_by_name", tags=["product"], response_model=ProductResponse)
def get_products_by_name(product: GetProductByNameDTO, product_factory = Depends(get_product_service)):
    products = product_factory.service.get_products_by_name(
        product_name = product.name
    )
    return ProductResponse(
        products = _list_product_entity_to_product_dto(products),
        message = "Se han obtenido los productos satisfactoriamente"
    )

@product_router.post("/get_products_by_store", tags=["product"], response_model=ProductResponse)
def get_products_by_store(product: GetProductByStoreDTO, product_factory = Depends(get_product_service)):
    products = product_factory.service.get_products_by_store(
        product_store = product.store
    )
    return ProductResponse(
        products = _list_product_entity_to_product_dto(products),
        message = "Se han obtenido los productos satisfactoriamente"
    )

@product_router.post("/get_all_products", tags=["product"], response_model=ProductResponse)
def get_all_products(product_factory = Depends(get_product_service)):
    products = product_factory.service.get_all_products()
    return ProductResponse(
        products = _list_product_entity_to_product_dto(products),
        message = "Se han obtenido los productos satisfactoriamente"
    )

@product_router.post("/delete_product", tags=["product"], response_model=ProductResponse)
def delete_product(product: DeleteProductDTO, product_factory = Depends(get_product_service)):
    product = product_factory.service.delete_product(
        product_name = product.name,
        product_store = product.store
    )
    return ProductResponse(
        products = [ProductDTO(
            name = product.name,
            store = product.store,
            current_price = product.current_price
        )],
        message=f"Se ha eliminado el producto {product.name} satisfactoriamente"
    )

@product_router.post("/update_product_name", tags=["product"], response_model=ProductResponse)
def update_product_name(product: UpdateProductNameDTO, product_factory = Depends(get_product_service)):
    upd_product = product_factory.service.update_product_name(
        product_name = product.name,
        product_store = product.store,
        new_name = product.new_name
    )
    return ProductResponse(
        products = [ProductDTO(
            name = upd_product.name,
            store = upd_product.store,
            current_price = upd_product.current_price
        )],
        message=f"Se ha actualizado el producto {product.name} satisfactoriamente"
    )

@product_router.post("/update_product_store", tags=["product"], response_model=ProductResponse)
def update_product_store(product: UpdateProductStoreDTO, product_factory = Depends(get_product_service)):
    upd_product = product_factory.service.update_product_store(
        product_name = product.name,
        product_store = product.store,
        new_store = product.new_store
    )
    return ProductResponse(
        products = [ProductDTO(
            name = upd_product.name,
            store = upd_product.store,
            current_price = upd_product.current_price
        )],
        message=f"Se ha actualizado el producto {product.name} satisfactoriamente"
    )

@product_router.post("/update_product_price", tags=["product"], response_model=ProductResponse)
def update_product_price(product: UpdateProductPriceDTO, product_factory = Depends(get_product_service)):
    upd_product = product_factory.service.update_product_price(
        product_name = product.name,
        product_store = product.store,
        new_price = product.new_price
    )
    return ProductResponse(
        products = [ProductDTO(
            name = upd_product.name,
            store = upd_product.store,
            current_price = upd_product.current_price
        )],
        message=f"Se ha actualizado el producto {product.name} satisfactoriamente"
    )