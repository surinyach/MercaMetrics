from exceptions.store_exception import StoreNotCreatedError, StoreNotNameError
from fastapi.responses import JSONResponse
from fastapi import FastAPI, Request

def store_error_handlers(app: FastAPI):

    @app.exception_handler(StoreNotCreatedError)
    def store_not_created_handler(request: Request, exc: StoreNotCreatedError):
          return JSONResponse(
               status_code = 500,
               content = {
                "error": "Error de insercion",
                "message": exc.message
            }
          )
     
    @app.exception_handler(StoreNotNameError)
    def store_not_name_handler(request: Request, exc: StoreNotNameError):
        return JSONResponse(
            status_code = 400,
            content = {
                "error": "Error de insercion",
                "message": exc.message
            }
        )