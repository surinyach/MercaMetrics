# Implementations
from services.implementation.store_service import StoreService
from repositories.implementation.store_repository import StoreRepository

# DB Sesion
from repositories.database import SessionLocal

class FactoryStoreService:
    def __init__(self, service: StoreService):
        self.service = service
    
def get_store_service():
    """
    Generates an instance of FactoryStoreService containing the available service methods
    """
    session = SessionLocal()
    try:
        s_repository = StoreRepository(session)
        s_service = StoreService(s_repository)
        yield FactoryStoreService(s_service)
    finally:
        session.close()