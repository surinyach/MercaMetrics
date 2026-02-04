from fastapi import APIRouter, Depends
from api.dto.store_dto import StoreDTO, StoreUpdateDTO, StoreResponse

from factories.store_factory import get_store_service

store_router = APIRouter()

@store_router.post("/create_store", tags=["store"], response_model=StoreResponse)
def create_store(store: StoreDTO, store_factory = Depends(get_store_service)):
    store_entity = store_factory.service.create_store(
        name = store.name
    )

    stores = []
    stores.append(StoreDTO(
        name = store_entity.name
    ))

    return StoreResponse(
        stores = stores,
        message = f"La tienda {store.name} se ha añadido satisfactoriamente"
    )

@store_router.post("/get_store_by_name", tags=["store"], response_model=StoreResponse)
def get_store_by_name(store: StoreDTO, store_factory = Depends(get_store_service)):
    get_store = store_factory.service.get_store_by_name(
        name = store.name
    )

    stores = []
    stores.append(StoreDTO(
        name = get_store.name
    ))

    return StoreResponse(
        stores = stores, 
        message = f"La tienda {store.name} se ha obtrenido satisfactoriamente"
    )

@store_router.post("/get_all_stores", tags=["store"], response_model=StoreResponse)
def get_all_stores(store_factory = Depends(get_store_service)):
    all_stores = store_factory.service.get_all_stores()

    all_stores_dto = []
    for store in all_stores:
        all_stores_dto.append(StoreDTO
            (name = store.name)   
        )

    return StoreResponse(
        stores = all_stores_dto,
        message = "Se han obtenido todas las tiendas del sistema satisfactoriamente"
    )

@store_router.post("/delete_store", tags=["store"], response_model=StoreResponse)
def delete_store(store: StoreDTO, store_factory = Depends(get_store_service)):
    delete_store = store_factory.service.delete_store(name = store.name)
    return StoreResponse(
        stores = [StoreDTO(name = delete_store.name)],
        message = f"Se ha eliminado la tienda {store.name} satisfactoriamente"
    )

@store_router.post("/update_store", tags=["store"], response_model=StoreResponse)
def update_store(store: StoreUpdateDTO, store_factory = Depends(get_store_service)):
    update_store = store_factory.service.update_store(name = store.name, new_name = store.new_name)
    return StoreResponse(
        stores = [StoreDTO(name = update_store.name)],
        message = f"Se ha actualizado el nombre de la tienda {store.name}, ahora se llama {store.new_name}"
    )