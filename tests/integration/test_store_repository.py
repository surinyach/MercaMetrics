import pytest
from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker

from repositories.implementation.store_repository import StoreRepository
from repositories.models.store_orm import Base, Store

# Creation of a memory database for the test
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
    return StoreRepository(db_session=db_session)

# Insert store success
def test_insert_store_success(repository, db_session):
    # Execution
    new_store = repository.insert_store(
        name = "mercadona"
    )

    # Verification 1. Expected result
    assert new_store is not None
    assert new_store.name == "mercadona"

    # Verification 2. Database
    db_store = db_session.query(Store).filter_by(name="mercadona").one()
    assert db_store.name == "mercadona"

# Get store success
def test_get_store_success(repository):
    # Insertion of a new store for test
    repository.insert_store(name = "Alcampo")

    # Execution
    get_store = repository.get_store(name = "Alcampo")

    # Verification 1. Expected result
    assert get_store is not None
    assert get_store.name == "Alcampo"

# Get store fail
def test_get_store_error(repository):
    # Execution with a non-existing store
    store = repository.get_store(name = "Fail")
    
    # Verification
    assert store is None
   
# Get all stores success
def test_get_all_stores_success(repository):
    # Insert stores into the test database
    repository.insert_store(name = "Mercadona")
    repository.insert_store(name = "Alcampo")
    repository.insert_store(name = "Lidl")

    # Execution
    all_stores = repository.get_all_stores()

    # Verification
    assert all_stores is not None
    assert len(all_stores) == 3

    flag = False
    for store in all_stores:
        if store.name == "Mercadona":
            flag = True
            break
    assert flag == True

# Erase store success
def test_erase_store_success(repository):
    # Insert one store into the test database
    repository.insert_store(name = "Aldi")

    # Execution
    del_store = repository.erase_store(name = "Aldi")

    # Verification
    assert del_store is not None
    assert del_store.name == "Aldi"
    store = repository.get_store(name = "Aldi")
    assert store is None

# Update store success
def test_update_store_success(repository):
    # Insert one store into the test database
    repository.insert_store(name = "Carrefour")

    # Insertion verification
    store = repository.get_store(name = "Carrefour")
    assert store.name == "Carrefour"

    # Execution
    update_store = repository.update_store(name = "Carrefour", new_name = "Capbrabo")

    # Verification
    assert update_store is not None
    assert update_store.name == "Capbrabo"
    store = repository.get_store(name = "Carrefour")
    assert store is None