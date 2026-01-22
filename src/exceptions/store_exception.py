class StoreNotNameError(Exception):
    def __init__(self):
        self.message = "Se debe introducir el nombre de la tienda"
        super().__init__(self.message)

class StoreNotCreatedError(Exception):
    def __init__(self):
        self.message = "Error creando la tienda"
        super().__init__(self.message)