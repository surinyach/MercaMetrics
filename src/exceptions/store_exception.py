class StoreNotNameError(Exception):
    def __init__(self):
        self.message = "Se debe introducir el nombre de la tienda"
        super().__init__(self.message)

class StoreNotCreatedError(Exception):
    def __init__(self):
        self.message = "Error creando la tienda"
        super().__init__(self.message)

class StoreNotFoundError(Exception):
    def __init__(self):
        self.message = "La tienda no se ha encontrado"
        super().__init__(self.message)

class StoreNotDeletedError(Exception):
    def __init__(self):
        self.message = "Ha ocurrido un error borrando la tienda"
        super().__init__(self.message)

class StoreNotUpdatedError(Exception):
    def __init__(self):
        self.message = "Ha ocurrido un error actualizando la tienda"
        super().__init__(self.message)
