# Implementations
from repositories.implementation.grocery_list_repository import GroceryListRepository
from services.implementation.grocery_list_service import GroceryListService

# DB Session
from repositories.database import SessionLocal

class FactoryGroceryListService:
    def __init__(self, service: GroceryListService):
        self.service = service


def get_grocery_list_service():
    """Generates an instance of FactorGroceryListService containing the available domain methods

    Returns:
        FactoryGroceryListService: A new factory grocery list with its corresponding service instance
    """
    session = SessionLocal()
    try:
        grocery_list_repository = GroceryListRepository(session)
        grocery_list_service = GroceryListService(repository = grocery_list_repository)
        yield FactoryGroceryListService(service = grocery_list_service)
    finally:
        session.close()