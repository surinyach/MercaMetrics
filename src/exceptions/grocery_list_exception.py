class ProductsNotProvided(Exception):
    def __init__(self):
        self.message = "Se debe incluir al menos un producto a la nueva lista de la compra"
        super().__init__(self.message)

class GroceryListNotCreated(Exception):
    def __init__(self):
        self.message = "Error creando la lista de la compra"
        super().__init__(self.message)

class IdNotProvided(Exception):
    def __init__(self):
        self.message = "Se debe enviar el identificador de la lista de la compra"
        super().__init__(self.message)

class GroceryListNotErased(Exception):
    def __init__(self):
        self.message = "Error eliminando la lista de la compra"
        super().__init__(self.message)

class MissingParameters(Exception):
    def __init__(self):
        self.message = "Faltan paráetros obligatorios en la petición"
        super().__init__(self.message)

class GroceryListNotUpdated(Exception):
    def __init__(self):
        self.message = "Error actualizando la lista de la compra"
        super().__init__(self.message)

class GroceryListNotGotten(Exception):
    def __init__(self):
        self.message = "Error obteniendo las listas de la compra"
        super().__init__(self.message)