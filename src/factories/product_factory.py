# Implementations
from services.implementation.product_service import ProductService
from repositories.implementation.product_repository import ProductRepository

# DB Session
from repositories.database import SessionLocal

# Aggregation classes
class FactoryProductService:
    def __init__(self, service: ProductService):
        self.service = service

def get_product_service():
    """
    Generates an instance of ProductService containing the available domain methods
    
    :return: A new product service with its corresponding service instance
    :rtype: ProductService
    """
    session = SessionLocal()
    p_repositorty = ProductRepository(session)
    p_service = ProductService(repository = p_repositorty)
    return FactoryProductService(service = p_service)