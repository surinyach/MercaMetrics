# Implementations
from services.implementation.product_service import ProductService
from repositories.implementation.product_repository import ProductRepository

# DB Session
from repositories.database import SessionLocal

class FactoryProductService:
    def __init__(self, service: ProductService):
        self.service = service

def get_product_service():
    """
    Generates an instance of FactoryProductService containing the available domain methods
    
    :return: A new product service with its corresponding service instance
    :rtype: FactoryProductService
    """
    session = SessionLocal()
    try:
        p_repositorty = ProductRepository(session)
        p_service = ProductService(repository = p_repositorty)
        yield FactoryProductService(service = p_service)
    finally:
        session.close()