import pytest
from typing import List
from datetime import datetime
from unittest.mock import MagicMock
from services.implementation.grocery_list_service import GroceryListService

from entities.product_entity import ProductEntity
from entities.grocery_list_entity import GroceryListEntity

@pytest.fixture
def mock_repository():
    return MagicMock()

@pytest.fixture
def grocery_list_service(mock_repository):
    return GroceryListService(repository=mock_repository)

# Global variables
product_names = ["pistachos", "pollo", "queso"]
store_names = ["mercadona", "alcampo", "lidl"]

# Auxiliar methods
def _get_products_entity_list() -> List[ProductEntity]:
    products = []
    for i in range(3):
        products.append(ProductEntity(
            id = i + 1, 
            store = store_names[i],
            current_price = 1.5,
            name = product_names[i]
        ))
    return products
    
# Successful grocery list insertion
def test_create_grocery_list_success(grocery_list_service, mock_repository):
    date = datetime.now
    products = _get_products_entity_list()
    mock_repository.create_grocery_list.return_value = GroceryListEntity(
        id = 1, date = date, products = products, active = True
    )
    
    new_grocery_list = grocery_list_service.create_grocery_list(
        products = products
    )

    # Verification
    assert new_grocery_list is not None
    assert len(new_grocery_list.products) == 3
    assert new_grocery_list.products[0].name == product_names[0]
    assert new_grocery_list.date == date
    assert new_grocery_list.active == True

    mock_repository.create_grocery_list.assert_called_once_with(
        products = products
    )

# Successful grocery list supression
def test_delete_grocery_list_success(grocery_list_service, mock_repository):
    date = datetime.now()
    products = _get_products_entity_list()
    mock_repository.delete_grocery_list.return_value = GroceryListEntity(
        id = 1, date = date, products = products, active = True
    )

    del_grocery_list = grocery_list_service.delete_grocery_list(
        id = 1
    )

    # Verification
    assert del_grocery_list is not None
    assert del_grocery_list.id == 1
    mock_repository.delete_grocery_list.assert_called_once_with(
        id = 1
    )

# Successful grocery list active update
def test_update_grocery_list_active_success(grocery_list_service, mock_repository):
    date = datetime.now()
    products = _get_products_entity_list()
    mock_repository.update_grocery_list_active.return_value = GroceryListEntity(
        id = 1, products = products, active = False, date = date 
    )

    upt_grocery_list = grocery_list_service.update_grocery_list_active(
        id = 1, 
        new_active = False
    )

    # Verification
    assert upt_grocery_list is not None
    assert upt_grocery_list.id == 1
    assert upt_grocery_list.active == False
    mock_repository.update_grocery_list_active.assert_called_once_with(
        id = 1, new_active = False
    )

# Successful grocery list products update
def test_update_grocery_list_products_success(grocery_list_service, mock_repository):
    date = datetime.now()
    new_products = _get_products_entity_list()
    mock_repository.update_grocery_list_products.return_value = [GroceryListEntity(
        id = 1, products = new_products, active = True, date = date
    )]

    upt_grocery_list = grocery_list_service.update_grocery_list_products(
        id = 1, new_products = new_products
    )

    # Verification
    assert upt_grocery_list is not None
    assert len(upt_grocery_list[0].products) == 3
    assert upt_grocery_list[0].products[1].name == product_names[1]
    mock_repository.update_grocery_list_products.assert_called_once_with(
        id = 1, new_product_list = new_products
    )

# Successful get all grocery lists
def test_get_all_grocery_lists_success(grocery_list_service, mock_repository):
    date = datetime.now()
    products = _get_products_entity_list()
    mock_repository.get_all_grocery_lists.return_value = [
        GroceryListEntity(
            id = 1, date = date, products = products, active = True
        ),
        GroceryListEntity(
            id = 2, date = date, products = products, active = False
        )
    ]

    grocery_lists = grocery_list_service.get_all_grocery_lists()

    # Verification
    assert grocery_lists is not None
    assert len(grocery_lists) == 2
    mock_repository.get_all_grocery_lists.assert_called_once()