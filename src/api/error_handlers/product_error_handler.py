from exceptions.product_exception import ProductParamsError, ProductPriceError, ProductNotCreated, ProductNotObtainedError, ProductNotUpdatedError, ProductNotDeletedError
from fastapi.responses import JSONResponse
from fastapi import FastAPI, Request

def JSON_response_maker(status_code: int, error: str, message: str) -> JSONResponse:
     return JSONResponse(
          status_code = status_code,
               content = {
                "error": error,
                "message": message
            }
     )

def product_error_handlers(app: FastAPI):

    @app.exception_handler(ProductNotCreated)
    def product_not_created_handler(request: Request, exc: ProductNotCreated):
        return JSON_response_maker(500, "Error de insercion", exc.message)
    
    @app.exception_handler(ProductPriceError)
    def product_price_error_handler(request: Request, exc: ProductPriceError):
        return JSON_response_maker(400, "Error de insercion", exc.message)

    @app.exception_handler(ProductParamsError)
    def product_params_error_handler(request: Request, exc: ProductParamsError):
        return JSON_response_maker(400, "Error de insercion", exc.message)
    
    @app.exception_handler(ProductNotObtainedError)
    def product_not_obtained_error_handler(request: Request, exc: ProductNotObtainedError):
        return JSON_response_maker(400, "Error de obtencion", exc.message)
    
    @app.exception_handler(ProductNotUpdatedError)
    def product_not_updated_error_handler(request: Request, exc: ProductNotUpdatedError):
        return JSON_response_maker(400, "Error de actualizacion", exc.message)
    
    @app.exception_handler(ProductNotDeletedError)
    def product_not_deleted_error_handler(request: Request, exc: ProductNotDeletedError):
        return JSON_response_maker(400, "Error de borrado", exc.message)