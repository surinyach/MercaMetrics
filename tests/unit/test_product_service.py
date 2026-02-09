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
        id = 1, name = "leche", store = "mercadona", current_price= 1.20
    )

    new_product = product_service.create_product("Leche", "Mercadona", 1.20)

    # Verification
    assert new_product.name == "leche"
    assert new_product.store == "mercadona"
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

# Get products by name success
def test_get_products_by_name_success(product_service, mock_repository):
    mock_repository.get_products_by_name.return_value = [
        ProductEntity(
            name = "pistachos",
            store = "mercadona",
            current_price = 5.0,
            id = 1
        ),
        ProductEntity(
            name = "pistachos",
            store = "alcampo",
            current_price = 6.0,
            id = 2
        )
    ]

    products = product_service.get_products_by_name(
        product_name = "pistachos"
    )

    assert len(products) == 2
    mock_repository.get_products_by_name.assert_called_once_with(
        product_name = "pistachos"
    )

# Get products by store success
def test_get_products_by_store_success(product_service, mock_repository):
    mock_repository.get_products_by_store.return_value = [
        ProductEntity(
            name = "pistachos",
            store = "mercadona",
            current_price = 5.0
        ),
        ProductEntity(
            name = "pollo",
            store = "mercadona",
            current_price = 100.0
        )
    ]

    products = product_service.get_products_by_store(
        product_store = "mercadona"
    )

    assert len(products) == 2
    mock_repository.get_products_by_store.assert_called_once_with(
        product_store = "mercadona"
    )

# Get all products success
def test_get_all_products(product_service, mock_repository):
    mock_repository.get_all_products.return_value = [
        ProductEntity(
            name = "pistachos",
            store = "mercadona",
            current_price = 5.0
        ),
        ProductEntity(
            name = "pollo",
            store = "alcampo",
            current_price = 100.0
        ),
        ProductEntity(
            name = "pollo",
            store = "mercadona",
            current_price = 700.0
        )
    ]

    products = product_service.get_all_products()

    assert len(products) == 3
    mock_repository.get_all_products.assert_called_once()

# Delete product success
def test_delete_product_success(product_service, mock_repository):
    mock_repository.delete_product.return_value = ProductEntity(
        name = "pistachos",
        store = "mercadona",
        current_price = 3.0,
        id = 1
    )

    product = product_service.delete_product(
        product_name = "pistachos",
        product_store = "mercadona"
    )
    
    assert product is not None
    mock_repository.delete_product.assert_called_once_with(
        product_name = "pistachos",
        product_store = "mercadona"
    )

# Update product name success
def test_update_product_name_success(product_service, mock_repository):
    mock_repository.update_product_name.return_value = ProductEntity(
        name = "pistachos",
        store = "mercadona",
        current_price = 3.0
    )

    product = product_service.update_product_name(
        product_name = "pollo",
        product_store = "mercadona",
        new_name = "pistachos"
    )

    assert product is not None
    assert product.name == "pistachos"
    mock_repository.update_product_name.assert_called_once_with(
        product_name = "pollo",
        product_store = "mercadona",
        new_name = "pistachos"
    )

# Update product store success
def test_update_product_store_success(product_service, mock_repository):
    mock_repository.update_product_store.return_value = ProductEntity(
        name = "pistachos",
        store = "alcampo",
        current_price = 3.0
    )

    product = product_service.update_product_store(
        product_name = "pollo",
        product_store = "mercadona",
        new_store = "alcampo"
    )

    assert product is not None
    assert product.store == "alcampo"
    mock_repository.update_product_store.assert_called_once_with(
        product_name = "pollo",
        product_store = "mercadona",
        new_store = "alcampo"
    )

# Update product name success
def test_update_product_price_success(product_service, mock_repository):
    mock_repository.update_product_price.return_value = ProductEntity(
        name = "pistachos",
        store = "mercadona",
        current_price = 6.0
    )

    product = product_service.update_product_price(
        product_name = "pollo",
        product_store = "mercadona",
        new_price = 6.0
    )

    assert product is not None
    assert product.current_price == 6.0
    mock_repository.update_product_price.assert_called_once_with(
        product_name = "pollo",
        product_store = "mercadona",
        new_price = 6.0
    )