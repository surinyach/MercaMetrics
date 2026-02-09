import pytest
from exceptions.product_exception import ProductPriceError
from entities.product_entity import ProductEntity

# Create product endpoint success
def test_api_create_product_success(client, mock_product_factory):
    # Mock configuration
    mock_product_factory.service.create_product.return_value = ProductEntity(
        name = "pan",
        store = "mercadona",
        current_price = 0.5
    )

    # JSON recieved from frontend
    payload = {
        "name": "Pan",
        "store": "Mercadona",
        "current_price": 0.50
    }

    response = client.post("/create_product", json=payload)

    # Verification
    assert response.status_code == 200
    data = response.json()
    assert data["products"][0]["name"] == "pan"
    assert data["products"][0]["store"] == "mercadona"
    assert data["products"][0]["current_price"] == 0.50

    mock_product_factory.service.create_product.assert_called_once_with(
        name = "Pan",
        store = "Mercadona",
        current_price = 0.50
    )

# Create product invalid price
def test_api_create_product_invalid_price(client, mock_product_factory):
    # Configure Mocks
    mock_product_factory.service.create_product.side_effect = ProductPriceError()

    # JSON recieved from the frontend. With incorrect price
    payload = {
        "name": "Pan",
        "store": "Mercadona",
        "current_price": -1.0
    }

    # Execution. Send post request to the endpoint
    response = client.post("/create_product", json=payload)

    # Verification
    assert response.status_code == 400
    data = response.json()
    assert data["error"] == "Error de insercion"
    assert data["message"] == "El precio del producto no es correcto"

    mock_product_factory.service.create_product.assert_called_once_with(
        name = "Pan",
        store = "Mercadona",
        current_price = -1.0
    )

# Get products by name success
def test_api_get_products_by_name(client, mock_product_factory):
    mock_product_factory.service.get_products_by_name.return_value = [
        ProductEntity(
            name = "pistachos",
            store = "mercadona",
            current_price = 3.0
        ),
        ProductEntity(
            name = "pistachos",
            store = "alcampo",
            current_price = 4.0
        )
    ]

    # JSON from the frontend
    payload = {
        "name": ""
    }

    # Execution
    response = client.post("/get_products_by_name", json=payload)

    # Verification
    assert response.status_code == 200
    data = response.json()
    assert data["products"][0]["name"] == "pistachos"
    assert data["products"][0]["store"] == "mercadona"
    assert data["products"][1]["name"] == "pistachos"
    assert data["products"][1]["store"] == "alcampo"
    assert data["message"] == "Se han obtenido los productos satisfactoriamente"

# Get products by store success
def test_api_get_products_by_store(client, mock_product_factory):
    mock_product_factory.service.get_products_by_store.return_value = [
        ProductEntity(
            name = "pistachos",
            store = "mercadona",
            current_price = 3.0
        ),
        ProductEntity(
            name = "pollo",
            store = "mercadona",
            current_price = 4.0
        )
    ]

    # JSON from the frontend
    payload = {
        "store": "mercadona"
    }

    # Execution
    response = client.post("/get_products_by_store", json=payload)

    # Verification
    assert response.status_code == 200
    data = response.json()
    assert data["products"][0]["name"] == "pistachos"
    assert data["products"][0]["store"] == "mercadona"
    assert data["products"][1]["name"] == "pollo"
    assert data["products"][1]["store"] == "mercadona"
    assert data["message"] == "Se han obtenido los productos satisfactoriamente"

# Get all products success
def test_api_get_all_products(client, mock_product_factory):
    mock_product_factory.service.get_all_products.return_value = [
        ProductEntity(
            name = "pistachos",
            store = "mercadona",
            current_price = 3.0
        ),
        ProductEntity(
            name = "pollo",
            store = "alcampo",
            current_price = 4.0
        )
    ]

    # JSON from the frontend
    payload = {}

    # Execution
    response = client.post("/get_all_products", json=payload)

    # Verification
    assert response.status_code == 200
    data = response.json()
    assert data["products"][0]["name"] == "pistachos"
    assert data["products"][0]["store"] == "mercadona"
    assert data["products"][1]["name"] == "pollo"
    assert data["products"][1]["store"] == "alcampo"
    assert data["message"] == "Se han obtenido los productos satisfactoriamente"

# Update product name success
def test_api_update_name_success(client, mock_product_factory):
    mock_product_factory.service.update_product_name.return_value = ProductEntity(
        name = "pistachos",
        store = "mercadona",
        current_price = 5.0
    )

    # JSON from the frontend
    payload = {
        "name": "pollo",
        "store": "mercadona",
        "new_name": "pistachos"
    }

    # Execution
    response = client.post("/update_product_name", json=payload)

    # Verification
    assert response.status_code == 200
    data = response.json()
    assert data["products"][0]["name"] == "pistachos"
    mock_product_factory.service.update_product_name.assert_called_once_with(
        product_name = "pollo",
        product_store = "mercadona",
        new_name = "pistachos"
    )
    assert data["message"] == "Se ha actualizado el producto pollo satisfactoriamente"

# Update product store success
def test_api_update_store_success(client, mock_product_factory):
    mock_product_factory.service.update_product_store.return_value = ProductEntity(
        name = "pistachos",
        store = "mercadona",
        current_price = 5.0
    )

    # JSON from the frontend
    payload = {
        "name": "pistachos",
        "store": "mercadona",
        "new_store": "alcampo"
    }

    # Execution
    response = client.post("/update_product_store", json=payload)

    # Verification
    assert response.status_code == 200
    data = response.json()
    assert data["products"][0]["name"] == "pistachos"
    mock_product_factory.service.update_product_store.assert_called_once_with(
        product_name = "pistachos",
        product_store = "mercadona",
        new_store = "alcampo"
    )
    assert data["message"] == "Se ha actualizado el producto pistachos satisfactoriamente"

# Update product price success
def test_api_update_price_success(client, mock_product_factory):
    mock_product_factory.service.update_product_price.return_value = ProductEntity(
        name = "pistachos",
        store = "mercadona",
        current_price = 7.0
    )

    # JSON from the frontend
    payload = {
        "name": "pistachos",
        "store": "mercadona",
        "new_price": 7.0
    }

    # Execution
    response = client.post("/update_product_price", json=payload)

    # Verification
    assert response.status_code == 200
    data = response.json()
    assert data["products"][0]["current_price"] == 7.0
    mock_product_factory.service.update_product_price.assert_called_once_with(
        product_name = "pistachos",
        product_store = "mercadona",
        new_price = 7.0
    )
    assert data["message"] == "Se ha actualizado el producto pistachos satisfactoriamente"

# Delete product success
def test_delete_product_success(client, mock_product_factory):
    mock_product_factory.service.delete_product.return_value = ProductEntity(
        name = "pistachos",
        store = "mercadona",
        current_price = 3.0
    )

    # JSON frontend
    payload = {
        "name": "pistachos",
        "store": "mercadona"
    }

    # Execution
    response = client.post("/delete_product", json=payload)

    # Verification
    assert response.status_code == 200
    data = response.json()
    assert data["products"][0]["name"] == "pistachos"
    assert data["message"] == "Se ha eliminado el producto pistachos satisfactoriamente"