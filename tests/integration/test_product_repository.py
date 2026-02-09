import pytest
from typing import Optional
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy import select

from repositories.implementation.product_repository import ProductRepository
from repositories.implementation.store_repository import StoreRepository

from repositories.models.product_orm import Base, Product

# Creation of a memory database only for the test
@pytest.fixture
def db_session():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    session = Session()
    yield session
    session.close()

@pytest.fixture
def repository(db_session):
    return ProductRepository(session=db_session)

# Global Variables
product_names = ["pistachos", "pollo"]
product_stores = ["mercadona", "alcampo"]
product_prices = [0.5, 0.6]

# Auxiliar Methods
def _insert_test_products_and_stores(db_session, repository, store_amount: int, p_names, p_stores, p_prices):
    store_repository = StoreRepository(db_session=db_session)
    for i in range(0, min(store_amount, len(product_stores))):
        store_repository.insert_store(product_stores[i])
    
    for i in range(0, len(p_names)):
        repository.insert_product(
            name = p_names[i],
            store = p_stores[i],
            current_price = p_prices[i]
        )        
    
# Insert product success
def test_insert_product_success(repository, db_session):
    # Insert the store into the test system
    _insert_test_products_and_stores(db_session, repository, 1, [], [], [])

    # Execution
    new_product = repository.insert_product(
        name = "arroz",
        store = "mercadona",
        current_price = 1.50
    )

    # Verification 1. Expected result
    assert new_product is not None
    assert new_product.name == "arroz"
    assert new_product.current_price == 1.50
    assert new_product.store == "mercadona"

    # Verification 2. Actually inserted into the db
    db_product = db_session.query(Product).filter_by(name="arroz").first()

    assert db_product is not None
    assert db_product.name == "arroz"
    assert db_product.store.name == "mercadona"
    assert db_product.current_price == 1.50

# Insert product fail. Not product name
def test_insert_product_fail(repository):
    # Execution
    new_product = repository.insert_product(
        name = None,
        store = "Mercadona",
        current_price = 5.0
    )  

    # Verification
    assert new_product is None

# Get products by name success
def test_get_products_by_name(repository, db_session):
    # Insert stores and products into test db
    p_names = ["pistachos", "pistachos"]
    _insert_test_products_and_stores(db_session, repository, 2, 
    p_names, product_stores, product_prices)

    # Executiom
    products = repository.get_products_by_name(
        product_name = "pistachos"
    )

    # Verification
    assert len(products) == 2
    flag = True
    for product in products:
        if product.name != "pistachos":
            flag = False
            break
        if product.current_price != 0.5 and product.current_price != 0.6:
            flag = False
            break
    assert flag


# Get products by store success
def test_get_products_by_store(repository, db_session):
    # Insert stores and products into test db
    p_stores = ["mercadona", "mercadona"]
    _insert_test_products_and_stores(db_session, repository, 1, 
    product_names, p_stores, product_prices)

    # Execution
    products = repository.get_products_by_store(product_store = "mercadona")

    # Verification
    assert len(products) == 2
    flag = True
    for product in products:
        if product.name != "pistachos" and product.name != "pollo":
            flag = False
            break
        if product.current_price != 0.5 and product.current_price != 0.6:
            flag = False
            break
    assert flag

# Get all products success
def test_get_all_products(repository, db_session):
    # Insert stores and products into test db
    _insert_test_products_and_stores(db_session, repository, 2,
    product_names, product_stores, product_prices)

    # Execution
    products = repository.get_all_products()

    # Verification
    assert len(products) == 2
    flag = True
    for product in products:
        if product.name != "pistachos" and product.name != "pollo":
            flag = False
            break
        if product.current_price != 0.5 and product.current_price != 0.6:
            flag = False
            break
        if product.store != "alcampo" and product.store != "mercadona":
            flag = False
            break
    assert flag

# Delete product success
def test_delete_product_success(repository, db_session):
    # Insert stores and products into test db
    _insert_test_products_and_stores(db_session, repository, 1,
    [product_names[0]], [product_stores[0]], [product_prices[0]])

    del_product = repository.delete_product(
        product_name = product_names[0],
        product_store = product_stores[0]
    )

    assert del_product is not None
    assert del_product.name == product_names[0]
    stmt = select(Product).where(
        Product.name == product_names[0] and Product.store == product_stores[0]
    )
    product = db_session.execute(stmt).scalars().first()
    assert product is None

# Update product name success
def test_update_product_name_success(repository, db_session):
    # Insert stores and products into test db
    _insert_test_products_and_stores(db_session, repository, 1,
    [product_names[0]], [product_stores[0]], [product_prices[0]])

    upt_product = repository.update_product_name(
        product_name = product_names[0],
        product_store = product_stores[0],
        new_name = product_names[1]
    )

    assert upt_product is not None
    assert upt_product.name == product_names[1]
    stmt = select(Product).where(
        Product.name == product_names[0] and Product.store == product_stores[0]
    )
    product = db_session.execute(stmt).scalars().first()
    assert product is None 

# Update product store
def test_update_product_store_success(repository, db_session):
    # Insert stores and products into test db
    _insert_test_products_and_stores(db_session, repository, 2,
    [product_names[0]], [product_stores[0]], [product_prices[0]])

    upt_product = repository.update_product_store(
        product_name = product_names[0],
        product_store = product_stores[0],
        new_store = product_stores[1]
    )

    assert upt_product is not None
    assert upt_product.store == product_stores[1]
    product = repository.get_products_by_store(product_stores[0])
    assert product is None

# Update product price
def test_update_product_price_success(repository, db_session):
    # Insert stores and products into test db
    _insert_test_products_and_stores(db_session, repository, 1, 
    [product_names[0]], [product_stores[0]], [product_prices[0]])

    # Insertion validation
    p = repository.get_products_by_name(
        product_name = product_names[0]
    )
    assert p[0].current_price == product_prices[0]

    upd_product = repository.update_product_price(
        product_name = product_names[0],
        product_store = product_stores[0],
        new_price = product_prices[1]
    )

    # Verification
    assert upd_product is not None
    assert upd_product.current_price == product_prices[1]