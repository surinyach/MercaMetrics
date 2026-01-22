from fastapi import APIRouter, Depends
from api.dto.store_dto import StoreDTO, StoreResponse

from factories.store_factory import get_store_service

store_router = APIRouter()

@store_router.post("/create_store", tags=["store"], response_model=StoreResponse)
def create_store(store: StoreDTO, s_service = Depends(get_store_service)):
    new_store = s_service.service.create_store(
        name = store.name
    )
    return StoreResponse(
        store = new_store,
        message = f"La tienda {store.name} se ha añadido satisfactoriamente"
    )