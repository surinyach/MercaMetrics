import pytest
from sqlalchemy import create_engine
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