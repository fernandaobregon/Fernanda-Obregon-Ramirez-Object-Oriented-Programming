from exceptions import CantidadInvalida, StockInsuficiente


class Product:
    def __init__(self, codigo, stock):
        self.codigo = codigo
        self.stock = stock

    def retirar(self, cantidad):
        # Validar que la cantidad sea un entero mayor que cero
        if not isinstance(cantidad, int) or cantidad <= 0:
            raise CantidadInvalida()
        # Validar que haya stock suficiente
        if cantidad > self.stock:
            raise StockInsuficiente()
        self.stock -= cantidad