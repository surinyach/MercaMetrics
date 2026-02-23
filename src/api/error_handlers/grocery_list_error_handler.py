from exceptions.grocery_list_exception import GroceryListNotCreated, GroceryListNotErased, GroceryListNotGotten, GroceryListNotUpdated, MissingParameters, IdNotProvided
from fastapi import FastAPI, Request

from api.error_handlers.json_response_mixin import JSONResponseMixin

def grocery_list_error_handlers(app: FastAPI):

    @app.exception_handler(GroceryListNotCreated)
    def grocerey_list_not_created(request: Request, exc: GroceryListNotCreated):
        return JSONResponseMixin.json_response_maker(500, "Error de insercion", exc.message)
    
    @app.exception_handler(GroceryListNotErased)
    def grocery_list_not_erased(request: Request, exc: GroceryListNotErased):
        return JSONResponseMixin.json_response_maker(400, "Error de borrado", exc.message)
    
    @app.exception_handler(GroceryListNotGotten)
    def grocery_list_not_gotten(request: Request, exc: GroceryListNotGotten):
        return JSONResponseMixin.json_response_maker(400, "Error de obtención", exc.message)
    
    @app.exception_handler(GroceryListNotUpdated)
    def grocery_list_not_updated(request: Request, exc: GroceryListNotUpdated):
        return JSONResponseMixin.json_response_maker(400, "Error de actualización", exc.message)
    
    @app.exception_handler(MissingParameters)
    def grocery_list_missing_parameters(request: Request, exc: MissingParameters):
        return JSONResponseMixin.json_response_maker(400, "Error con los parámetros proporcionados", exc.message)
    
    @app.exception_handler(IdNotProvided)
    def grocery_list_missing_id(request: Request, exc: IdNotProvided):
        return JSONResponseMixin.json_response_maker(400, "Error con los parámetros proporcionados", exc.message)
    
