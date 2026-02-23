from exceptions.store_exception import StoreNotCreatedError, StoreNotNameError, StoreNotFoundError, StoreNotDeletedError, StoreNotUpdatedError
from fastapi import FastAPI, Request

from api.error_handlers.json_response_mixin import JSONResponseMixin

def store_error_handlers(app: FastAPI):

    @app.exception_handler(StoreNotCreatedError)
    def store_not_created_handler(request: Request, exc: StoreNotCreatedError):
          return JSONResponseMixin.json_response_maker(500, "Error de insercion", exc.message)
     
    @app.exception_handler(StoreNotNameError)
    def store_not_name_handler(request: Request, exc: StoreNotNameError):
        return JSONResponseMixin.json_response_maker(400, "Error de insercion", exc.message)
    
    @app.exception_handler(StoreNotFoundError)
    def store_not_found_handler(request: Request, exc: StoreNotFoundError):
        return JSONResponseMixin.json_response_maker(400, "Error de obtención", exc.message)
    
    @app.exception_handler(StoreNotUpdatedError)
    def store_not_updated_handler(request: Request, exc: StoreNotUpdatedError):
        return JSONResponseMixin.json_response_maker(400, "Error de actualización", exc.message)
    
    @app.exception_handler(StoreNotDeletedError)
    def store_not_deleted_handler(request: Request, exc: StoreNotDeletedError):
        return JSONResponseMixin.json_response_maker(400, "Error de borrado", exc.message)