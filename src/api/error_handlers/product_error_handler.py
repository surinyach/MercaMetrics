from exceptions.product_exception import ProductParamsError, ProductPriceError, ProductNotCreated, ProductNotObtainedError, ProductNotUpdatedError, ProductNotDeletedError
from fastapi import FastAPI, Request

from api.error_handlers.json_response_mixin import JSONResponseMixin

def product_error_handlers(app: FastAPI):

    @app.exception_handler(ProductNotCreated)
    def product_not_created_handler(request: Request, exc: ProductNotCreated):
        return JSONResponseMixin.json_response_maker(500, "Error de insercion", exc.message)
    
    @app.exception_handler(ProductPriceError)
    def product_price_error_handler(request: Request, exc: ProductPriceError):
        return JSONResponseMixin.json_response_maker(400, "Error de insercion", exc.message)

    @app.exception_handler(ProductParamsError)
    def product_params_error_handler(request: Request, exc: ProductParamsError):
        return JSONResponseMixin.json_response_maker(400, "Error de insercion", exc.message)
    
    @app.exception_handler(ProductNotObtainedError)
    def product_not_obtained_error_handler(request: Request, exc: ProductNotObtainedError):
        return JSONResponseMixin.json_response_maker(400, "Error de obtencion", exc.message)
    
    @app.exception_handler(ProductNotUpdatedError)
    def product_not_updated_error_handler(request: Request, exc: ProductNotUpdatedError):
        return JSONResponseMixin.json_response_maker(400, "Error de actualizacion", exc.message)
    
    @app.exception_handler(ProductNotDeletedError)
    def product_not_deleted_error_handler(request: Request, exc: ProductNotDeletedError):
        return JSONResponseMixin.json_response_maker(400, "Error de borrado", exc.message)