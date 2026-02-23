from entities.store_entity import StoreEntity
from api.dto.store_dto import StoreDTO
from exceptions.store_exception import StoreNotNameError, StoreNotFoundError
import json

# Create store enpoint success
def test_api_create_store_success(client, mock_store_factory):
    # Mock configuration
    mock_store_factory.service.create_store.return_value = StoreEntity(
        name = "alcampo"
    )
    
    # JSON recieved from frontend
    payload = {
        "name": "Alcampo"
    }

    response = client.post("/create_store", json=payload)

    # Verification
    assert response.status_code == 200
    data = response.json()
    assert data["stores"][0]["name"] == "alcampo"

    mock_store_factory.service.create_store.assert_called_once_with(
        name = "Alcampo"
    )

# Create store fail: not name
def test_api_create_store_not_name(client, mock_store_factory):
    # Mock configuration
    mock_store_factory.service.create_store.side_effect = StoreNotNameError()

    # JSON recieved from the frontend. With no name
    payload = {
        "name": ""
    }

    response = client.post("/create_store", json=payload)

    # Verification
    assert response.status_code == 400
    data = response.json()
    assert data["error"] == "Error de insercion"
    assert data["message"] == "Se debe introducir el nombre de la tienda"

# Get store success
def test_api_get_store_by_name_success(client, mock_store_factory):
    # Configure mock
    mock_store_factory.service.get_store_by_name.return_value = StoreEntity(
        name = "alcampo"
    )

    # JSON recieved from the frontend
    payload = {
        "name": "Alcampo"
    }

    response = client.post("/get_store_by_name", json=payload)

    # Verification
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == "La tienda Alcampo se ha obtrenido satisfactoriamente"
    assert data["stores"][0]["name"] == "alcampo"

    mock_store_factory.service.get_store_by_name.assert_called_once_with(
        name = "Alcampo"
    )

# Get all stores success
def test_api_get_all_stores_sucess(client,  mock_store_factory):
    # Configure mock
    mock_store_factory.service.get_all_stores.return_value = [
        StoreEntity(name = "mercadona"),
        StoreEntity(name = "alcampo"), 
        StoreEntity(name = "lidl")
    ]

    # JSON recieved from the frontend
    payload = {}

    response = client.post("/get_all_stores", json=payload)

    # Verification
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == "Se han obtenido todas las tiendas del sistema satisfactoriamente"
    check_stores = [StoreDTO(name = "mercadona"), StoreDTO(name = "alcampo"), StoreDTO(name = "lidl")]
    flag = 0
    for i in range(0, len(data["stores"])):
        if data["stores"][i]["name"] == check_stores[i].name:
            flag += 1
    assert flag == 3

# Delete store success
def test_api_delete_store_sucess(client, mock_store_factory):
    # Configure mock
    mock_store_factory.service.delete_store.return_value = StoreEntity(name = "mercadona")

    # JSON recieved from the frontend
    payload = {
        "name": "mercadona"
    }

    response = client.post("/delete_store", json=payload)

    # Verification
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == "Se ha eliminado la tienda mercadona satisfactoriamente"
    assert data["stores"][0]["name"] == "mercadona"

# Update store success
def test_api_update_store_success(client, mock_store_factory):
    #Configure mock
    mock_store_factory.service.update_store.return_value = StoreEntity(name = "alcampo")

    # JSON recieved from the frontend
    payload = {
        "name": "mercadona",
        "new_name": "alcampo"
    }

    response = client.post("/update_store", json=payload)

    # Verification
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == "Se ha actualizado el nombre de la tienda mercadona, ahora se llama alcampo"
    assert data["stores"][0]["name"] == "alcampo"