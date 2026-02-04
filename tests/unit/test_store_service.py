import pytest
from unittest.mock import MagicMock

from services.implementation.store_service import StoreService
from entities.store_entity import StoreEntity

from exceptions.store_exception import StoreNotNameError, StoreNotCreatedError

@pytest.fixture
def mock_repository():
    return MagicMock()

@pytest.fixture
def store_service(mock_repository):
    return StoreService(repository=mock_repository)

# Successful store insertion
def test_create_store_success(store_service, mock_repository):
    mock_repository.insert_store.return_value = StoreEntity(
        name = "mercadona", 
        id = 1
    )

    new_store = store_service.create_store("mercadona")

    assert new_store.id == None
    assert new_store.name == "mercadona"
    mock_repository.insert_store.assert_called_once()

# Not name store insertion error
def test_create_store_not_name_error(store_service):
    with pytest.raises(StoreNotNameError):
        store_service.create_store(None)

# Error repository insertion error
def test_create_store_repository_error(store_service, mock_repository):
    mock_repository.insert_store.return_value = None
    with pytest.raises(StoreNotCreatedError):
        store_service.create_store("mercadona")

# Successful store get
def test_get_store_success(store_service, mock_repository):
    mock_repository.get_store.return_value = StoreEntity(
        name = "alcampo",
        id = 2
    )

    store = store_service.get_store_by_name("alcampo")

    assert store.id == None
    assert store.name == "alcampo"
    mock_repository.get_store.assert_called_once()

# Successful store delete
def test_delete_store_success(store_service, mock_repository):
    mock_repository.erase_store.return_value = StoreEntity(
        name = "mercadona",
        id = 1
    )

    store = store_service.delete_store(name = "mercadona")

    assert store.id == None
    assert store.name == "mercadona"
    mock_repository.erase_store.assert_called_once_with(name = "mercadona")

# Successful store update
def test_update_store_success(store_service, mock_repository):
    mock_repository.update_store.return_value = StoreEntity(
        name = "alcampo",
        id = 1
    )

    store = store_service.update_store(name = "mercadona", new_name = "alcampo")

    assert store.id == None
    assert store.name == "alcampo"
    mock_repository.update_store.assert_called_once_with(name = "mercadona", new_name = "alcampo")