import pytest
from exceptions.product_exception import ProductPriceError

# Create product endpoint success
def test_api_create_product_success(client, mock_product_factory):
    # Mock configuration
    mock_product_factory.service.create_product.return_value = {
        "name": "Pan",
        "store": "Mercadona",
        "current_price": 0.50
    }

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
    assert data["product"]["name"] == "Pan"
    assert data["product"]["current_price"] == 0.50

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