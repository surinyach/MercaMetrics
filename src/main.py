from fastapi import FastAPI
from repositories.database import engine, Base

# All models have to be imported before running the app to avoid
# foreign key errors due 'not found reference table'
from repositories import models

from api.routers.product_router import product_router
from api.error_handlers.product_error_handler import product_error_handlers

from api.routers.store_router import store_router
from api.error_handlers.store_error_handler import store_error_handlers

from api.routers.grocery_list_router import grocery_list_router
from api.error_handlers.grocery_list_error_handler import grocery_list_error_handlers

# Create app instance
app = FastAPI()

# Create database tables in the database
Base.metadata.create_all(bind=engine)

# Include routers
app.include_router(product_router)
app.include_router(store_router)
app.include_router(grocery_list_router)

# Error handlers
product_error_handlers(app)
store_error_handlers(app)
grocery_list_error_handlers(app)