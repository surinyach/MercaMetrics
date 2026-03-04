import pytest
from datetime import datetime
from typing import List

from entities.grocery_list_entity import GroceryListEntity
from entities.product_entity import ProductEntity

from exceptions.grocery_list_exception import GroceryListNotCreated

# Global variables
product_names = ["leche", "garbanzos", "atún"]
store_names = ["mercadona", "carrefour", "alcampo"]

# Auxiliar methods
def _get_product_list() -> List[ProductEntity]:
    products = []
    for i in range(3):
        products.append(ProductEntity(
            name = product_names[i],
            store = store_names[i],
            current_price = 1.5,
        ))
    return products

def _generate_products_payload(name, payload, product_names, store_names):
    if name not in payload:
        payload[name] = []

    for i in range(len(product_names)):
        payload[name].append({
            "name": product_names[i],
            "store": store_names[i],
            "current_price": 1.5
        })
    
    return payload

# Create grocery list endpoint success
def test_api_create_grocery_list_success(client, mock_grocery_list_factory):
    date = datetime.now()
    products = _get_product_list()
    # Mock configuration
    mock_grocery_list_factory.service.create_grocery_list.return_value = GroceryListEntity(
        id = 1,
        date = date,
        active = True,
        products = products
    )

    # JSON recieved from frontend
    payload = {}
    payload = _generate_products_payload("products", payload, product_names, store_names)

    response = client.post("create_grocery_list", json=payload)

    # Verification
    assert response.status_code == 200
    data = response.json()
    assert len(data["grocery_lists"][0]["products"]) == 3
    assert data["grocery_lists"][0]["products"][0]["name"] == product_names[0]
    assert data["grocery_lists"][0]["products"][1]["store"] == store_names[1]
    assert data["grocery_lists"][0]["date"] == date.strftime('%Y-%m-%dT%H:%M:%S.%f')
    assert data["grocery_lists"][0]["active"] == True
    assert data["message"] == "Lista de la compra creada satisfactoriamente"

    mock_grocery_list_factory.service.create_grocery_list.assert_called_once_with(
        products = products
    )

# Create grocery list endpoint fail: No products provided
def test_create_grocery_list_fail(client):
    # JSON recieved from the frontend
    payload = {}

    # Execution
    response = client.post("/create_grocery_list", json = payload)

    # Verification
    assert response.status_code == 422

# Create grocery list endpoint fail: Product not existing
def test_create_grocery_list_fail(client, mock_grocery_list_factory):
    # Configure Mock
    mock_grocery_list_factory.service.create_grocery_list.side_effect = GroceryListNotCreated()

    # JSON recieved from the client
    payload = {}
    payload = _generate_products_payload("products", payload, product_names, store_names)

    # Execution
    response = client.post("create_grocery_list", json = payload)

    # Verification
    assert response.status_code == 500
    data = response.json()
    assert data["error"] == "Error de insercion"
    assert data["message"] == "Error creando la lista de la compra"
    mock_grocery_list_factory.service.create_grocery_list.assert_called_once()

# Delete grocery list endpoint success
def test_delete_grocery_list_success(client, mock_grocery_list_factory):
    date = datetime.now()
    products = _get_product_list()

    # Configure Mock
    mock_grocery_list_factory.service.delete_grocery_list.return_value = GroceryListEntity(
        date = date, 
        id = 1,
        products = products,
        active = True
    )

    # JSON recieved from frontend
    payload = {"id": 1}

    # Execution
    response = client.post("/delete_grocery_list", json=payload)

    # Verification
    assert response.status_code == 200
    data = response.json()
    assert data["grocery_lists"][0]["id"] == 1
    mock_grocery_list_factory.service.delete_grocery_list.assert_called_once_with(
        id = 1
    )

# Update grocery list active success
def test_update_grocery_list_active_success(mock_grocery_list_factory, client):
    date = datetime.now()
    products = _get_product_list()

    # Mock configuration
    mock_grocery_list_factory.service.update_grocery_list_active.return_value = GroceryListEntity(
        id = 1,
        date = date,
        products = products,
        active = False
    )
    
    # JSON recieved from frontend
    payload = {
        "id": 1,
        "new_active": False
    }

    # Execution
    response = client.post("/update_grocery_list_active", json=payload)

    # Verification
    assert response.status_code == 200
    data = response.json()
    assert data["grocery_lists"][0]["active"] == False
    mock_grocery_list_factory.service.update_grocery_list_active.assert_called_once_with(
        id = 1,
        new_active = False
    )

# Update grocery lists products success
def test_update_grocery_list_products(mock_grocery_list_factory, client):
    new_products = _get_product_list()
    date = datetime.now()

    # Mock configuration
    mock_grocery_list_factory.service.update_grocery_list_products.return_value = GroceryListEntity(
        date = date,
        id = 1,
        products = new_products,
        active = True
    )

    # JSON recieved from frontend
    payload = {"id": 1}
    payload = _generate_products_payload("new_products", payload, product_names, store_names)

    # Execution
    response = client.post("/update_grocery_list_products", json=payload)

    # Verification
    assert response.status_code == 200
    data = response.json()
    assert data["grocery_lists"][0]["products"][0]["name"] == product_names[0]
    assert data["grocery_lists"][0]["products"][1]["store"] == store_names[1]
    mock_grocery_list_factory.service.update_grocery_list_products.assert_called_once_with(
        id = 1, 
        new_products = new_products
    )

# Get all grocery lists success
def test_get_all_grocery_lists_success(mock_grocery_list_factory, client):
    products = _get_product_list()
    date = datetime.now()

    # Mock configuration
    mock_grocery_list_factory.service.get_all_grocery_lists.return_value = [
        GroceryListEntity(
            date = date,
            products = products,
            active = True,
            id = 1
        ),
        GroceryListEntity(
            date = date,
            products = products,
            active = False,
            id = 2
        )
    ]

    # Execution
    response = client.get("/get_all_grocery_lists")

    # Verfication
    assert response.status_code == 200
    data = response.json()
    assert len(data["grocery_lists"]) == 2
    mock_grocery_list_factory.service.get_all_grocery_lists.assert_called_once()