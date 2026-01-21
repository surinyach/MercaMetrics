from fastapi import APIRouter, Depends
from api.dto.product_dto import ProductDTO, ProductResponse

from factories.product_factory import get_product_service

product_router = APIRouter()

@product_router.post("/create_product", tags=["product"], response_model=ProductResponse)
def create_product(product: ProductDTO, p_service = Depends(get_product_service)):
    new_product =  p_service.service.create_product(
        name = product.name,
        store = product.store,
        current_price = product.current_price
    )
    return ProductResponse(
        product = new_product,
        message = "Producto creado satisfactoriamente"
    )