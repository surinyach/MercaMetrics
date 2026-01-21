class ProductNotFoundError(Exception):
    def __init__(self):
        self.message = "El producto no se ha encontrado"
        super().__init__(self.message)

class ProductPriceError(Exception):
    def __init__(self):
        self.message = "El precio del producto no es correcto"
        super().__init__("El precio del producto no es correcto")

class ProductParamsError(Exception):
    def __init__(self):
        self.message = "El productro debe tener un nombre y una tienda asociada"
        super().__init__(self.message)

class ProductNotCreated(Exception):
    def __init__(self):
        self.message = "Se ha producido un error al crear el producto"
        super().__init__(self.message)