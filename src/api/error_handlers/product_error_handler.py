from exceptions.product_exception import ProductNotFoundError, ProductParamsError, ProductPriceError, ProductNotCreated
from fastapi.responses import JSONResponse
from fastapi import FastAPI, Request

def product_error_handlers(app: FastAPI):

    @app.exception_handler(ProductNotCreated)
    async def product_not_created_handler(request: Request, exc: ProductNotCreated):
        return JSONResponse(
            status_code = 500,
            content = {
                "error": "Error de insercion",
                "message": exc.message
            }
        )
    
    @app.exception_handler(ProductPriceError)
    async def product_price_error_handler(request: Request, exc: ProductPriceError):
        return JSONResponse(
            status_code = 400,
            content = {
                "error": "Error de insercion",
                "message": exc.message
            }
        )

    @app.exception_handler(ProductParamsError)
    async def product_params_error_handler(request: Request, exc: ProductParamsError):
        return JSONResponse(
            status_code = 400,
            content = {
                "error": "Error de insercion",
                "message": exc.message
            }
        )