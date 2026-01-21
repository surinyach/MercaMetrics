import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from repositories.implementation.product_repository import ProductRepository
from repositories.models.product_orm import Base, Product
from exceptions.product_exception import ProductNotCreated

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

# Insert product success
def test_insert_product_success(repository, db_session):
    # Execution
    new_product = repository.insert_product(
        name = "Arroz",
        store = "Mercadona",
        current_price = 1.50
    )

    # Verification 1. Expected result
    assert new_product is not None
    assert new_product.name == "Arroz"
    assert new_product.current_price == 1.50

    # Verification 2. Actually inserted into the db
    db_product = db_session.query(Product).filter_by(name="Arroz").first()

    assert db_product is not None
    assert db_product.name == "Arroz"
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