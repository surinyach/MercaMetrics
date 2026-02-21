import pytest
from sqlalchemy import create_engine, select, insert
from sqlalchemy.orm import sessionmaker

from repositories.implementation.grocery_list_repository import GroceryListRepository
from repositories.implementation.product_repository import ProductRepository
from repositories.implementation.store_repository import StoreRepository

from repositories.models.grocery_list_orm import Base, GroceryList

from entities.product_entity import ProductEntity
from typing import List

from datetime import datetime

# Creation of a memory database for the test
@pytest.fixture
def db_session():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind = engine)
    session = Session()
    yield session
    session.close()

@pytest.fixture
def repository(db_session):
    return GroceryListRepository(db_session=db_session)

# Global variables
product_names = ["pistachos", "pollo", "queso"]
store_names = ["mercadona", "alcampo", "lidl"]

# Auxiliar methods
def _insert_products(db_session, product_names, store_names) -> List[ProductEntity]:

    # Insert stores into test db
    store_repository = StoreRepository(db_session=db_session)
    for store in store_names:
        store_repository.insert_store(name = store)

    # Insert products into test db
    # Get product entity list
    product_repository = ProductRepository(session=db_session)
    product_list = []
    for i in range(0, len(product_names)):
        product_list.append(product_repository.insert_product(
            name = product_names[i],
            store = store_names[i],
            current_price = 0.5
        ))

    return product_list

def _insert_grocery_lists(repository: GroceryListRepository, number: int, product_list: List[ProductEntity]):
    for i in range(0, number):
        repository.create_grocery_list(product_list)

# Insert grocery list success
def test_create_grocery_list_success(repository, db_session):
    # Insert and get products
    product_list = _insert_products(db_session, product_names, store_names)

    # Execution
    new_grocery_list = repository.create_grocery_list(product_list)

    # Verification
    assert new_grocery_list is not None
    assert new_grocery_list.active == True
    assert len(new_grocery_list.products) == len(product_names)
    assert new_grocery_list.products[0].store == store_names[0]
    assert new_grocery_list.products[0].current_price == 0.5

    stmt = select(GroceryList).where(GroceryList.id == new_grocery_list.id)
    check_grocery_list = db_session.execute(stmt).scalars().one()
    assert new_grocery_list.id == check_grocery_list.id

# Delete grocery list success
def test_delete_grocery_list_success(repository, db_session):
    # Insert one grocery list into the test database
    product_list = _insert_products(db_session, product_names, store_names)
    new_grocery_list = repository.create_grocery_list(product_list)
    del_id = new_grocery_list.id

    # Execution
    del_grocery_list = repository.delete_grocery_list(del_id)

    # Verification
    assert del_grocery_list is not None
    assert del_grocery_list.products[0].name == product_names[0]
    assert del_grocery_list.id == del_id

    stmt = select(GroceryList).where(GroceryList.id == del_id)
    with pytest.raises(Exception):
        db_session.execute(stmt).scalars().one()

# Update grocery list active success
def test_update_grocery_list_active_success(repository, db_session):
    # Insert one grocery list into the test database
    product_list = _insert_products(db_session, product_names, store_names)
    new_grocery_list = repository.create_grocery_list(product_list)
    upt_id = new_grocery_list.id

    # Execution
    upt_grocery_list = repository.update_grocery_list_active(upt_id, new_active = False)

    # Verification
    assert upt_grocery_list is not None
    assert upt_grocery_list.products[0].name == product_names[0]
    assert upt_grocery_list.active == False
    assert upt_grocery_list.id == new_grocery_list.id

# Update grocery list products success
def test_update_grocery_list_products_success(repository, db_session):
    # Insert one grocery list into the test database
    product_list = _insert_products(db_session, product_names, store_names)
    new_grocery_list = repository.create_grocery_list(product_list)
    upt_id = new_grocery_list.id

    # Execution
    new_product_names = ["lentejas", "huevos"]
    new_product_list = _insert_products(db_session, new_product_names, store_names)
    upt_grocery_list = repository.update_grocery_list_products(
        id = upt_id,
        new_product_list = new_product_list
    )

    # Verification
    assert upt_grocery_list is not None
    assert len(upt_grocery_list.products) == 2
    assert upt_grocery_list.products[0].name == new_product_names[0]
    assert upt_grocery_list.products[0].store == store_names[0]

# Get all grocery lists success
def test_get_all_grocery_lists_success(repository, db_session):
    # Insert grocery lists into the test database
    product_list = _insert_products(db_session, product_names, store_names)
    _insert_grocery_lists(repository, 3, product_list)

    # Execution
    grocery_lists = repository.get_all_grocery_lists()

    # Verification
    assert grocery_lists is not None
    assert len(grocery_lists) == 3
    assert grocery_lists[1].products[1].name == product_names[1]
    assert grocery_lists[0].active == True

# Get grocery lists by date success
def test_get_grocery_lists_by_date_success(repository, db_session):
    # Insert grocery lists into the test database
    product_list = _insert_products(db_session, product_names, store_names)
    _insert_grocery_lists(repository, 3, product_list)
    grocery_lists = repository.get_all_grocery_lists()

    # Execution
    date_grocery_list = repository.get_grocery_lists_by_date(grocery_lists[0].date)

    # Verification
    assert date_grocery_list is not None
    assert date_grocery_list[0].date == grocery_lists[0].date
    assert date_grocery_list[0].products[0].name == product_names[0]
    assert len(date_grocery_list) == 1