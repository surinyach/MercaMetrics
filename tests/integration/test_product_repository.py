import pytest
from typing import Optional
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from repositories.implementation.product_repository import ProductRepository
from repositories.implementation.store_repository import StoreRepository

from repositories.models.product_orm import Base, Product
from repositories.models.store_orm import Store
from entities.store_entity import StoreEntity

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


def insert_test_store(db_session, store_name: str) -> Optional[StoreEntity]:
    store_repository = StoreRepository(db_session=db_session)
    return store_repository.insert_store(store_name)
    
# Insert product success
def test_insert_product_success(repository, db_session):
    # Insert the store into the test system
    store = insert_test_store(db_session, "mercadona")
    print(f"DEBUG: Store ID de la funcion es {store.id}")

    store_db = db_session.query(Store).filter_by(name="mercadona").first()
    print(f"DEBUG: Store ID de la query es {store_db.id}")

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
    assert db_product.store_id == store.id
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