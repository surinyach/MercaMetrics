from factories.product_factory import get_product_service, FactoryProductService
from factories.store_factory import get_store_service, FactoryStoreService
from factories.grocery_list_factory import get_grocery_list_service, FactoryGroceryListService

from fastapi.testclient import TestClient
from main import app
from unittest.mock import MagicMock
import pytest

# Product factory mock
@pytest.fixture
def mock_product_factory():
    mock_service = MagicMock()
    real_factory_mock_service = FactoryProductService(service = mock_service)

    app.dependency_overrides[get_product_service] = lambda: real_factory_mock_service
    yield real_factory_mock_service

    app.dependency_overrides.clear()

# Store factory mock
@pytest.fixture
def mock_store_factory():
    mock_service = MagicMock()
    real_factory_mock_service = FactoryStoreService(service = mock_service)

    app.dependency_overrides[get_store_service] = lambda: real_factory_mock_service
    yield real_factory_mock_service

    app.dependency_overrides.clear()

# Grocery List factory mock
@pytest.fixture
def mock_grocery_list_factory():
    mock_service = MagicMock()
    real_factory_mock_service = FactoryGroceryListService(service = mock_service)

    app.dependency_overrides[get_grocery_list_service] = lambda: real_factory_mock_service
    yield real_factory_mock_service

    app.dependency_overrides.clear

# Test FastAPI client
@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c