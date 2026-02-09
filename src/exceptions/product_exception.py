class ProductPriceError(Exception):
    def __init__(self):
        self.message = "El precio del producto no es correcto"
        super().__init__(self.message)

class ProductParamsError(Exception):
    def __init__(self):
        self.message = "El productro debe tener un nombre y una tienda asociada"
        super().__init__(self.message)

class ProductNotCreated(Exception):
    def __init__(self):
        self.message = "Se ha producido un error al crear el producto"
        super().__init__(self.message)

class ProductNotObtainedError(Exception):
    def __init__(self):
        self.message = "Se ha producido un error obteniendo los productos"
        super().__init__(self.message)

class ProductNotUpdatedError(Exception):
     def __init__(self):
        self.message = "Se ha producido un error actualizando el producto"
        super().__init__(self.message)

class ProductNotDeletedError(Exception):
    def __init__(self):
        self.message = "Se ha producido un error eliminando el producto"
        super().__init__(self.message)