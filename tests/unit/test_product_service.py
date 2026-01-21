import pytest
from unittest.mock import MagicMock
from services.implementation.product_service import ProductService
from entities.product_entity import ProductEntity
from exceptions.product_exception import ProductPriceError, ProductParamsError

@pytest.fixture
def mock_repository():
    return MagicMock()

@pytest.fixture
def product_service(mock_repository):
    return ProductService(repository=mock_repository)

# Successful product insertion
def test_create_product_success(product_service, mock_repository):
    mock_repository.insert_product.return_value = ProductEntity(
        id = 1, name = "Leche", store = "Mercadona", current_price= 1.20
    )

    new_product = product_service.create_product("Leche", "Mercadona", 1.20)

    # Verification
    assert new_product.name == "Leche"
    assert new_product.current_price == 1.20
    mock_repository.insert_product.assert_called_once()

# Incorrect price
def test_create_product_bad_price(product_service):
    with pytest.raises(ProductPriceError):
        product_service.create_product("Leche", "Mercadona", -5.0)

# Non existing name
def test_create_product_no_name(product_service):
    with pytest.raises(ProductParamsError):
        product_service.create_product(None, "Mercadona", 2.0)

# Non existing store
def test_create_product_no_store(product_service):
    with pytest.raises(ProductParamsError):
        product_service.create_product("Leche", None, 3.0)