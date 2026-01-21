from fastapi import FastAPI
from repositories.database import engine, Base

from api.routers.product_router import product_router
from api.error_handlers.product_error_handler import product_error_handlers

# Create app instance
app = FastAPI()

# Create database tables in the database
Base.metadata.create_all(bind=engine)

# Include routers
app.include_router(product_router)

# Error handlers
product_error_handlers(app)