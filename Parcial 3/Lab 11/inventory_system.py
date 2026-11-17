class Product:
    def __init__(self, codigo, stock):
        self.codigo = codigo
        self.stock = stock
    def retirar(self, cantidad):
        if cantidad > self.stock:
            raise ValueError("No hay suficiente stock disponible.")
        if not isinstance(cantidad, int) or cantidad <= 0:
            raise ValueError("La cantidad debe ser un entero positivo.")
        self.stock -= cantidad
#validate that the quantity is greater than zero and is an integer