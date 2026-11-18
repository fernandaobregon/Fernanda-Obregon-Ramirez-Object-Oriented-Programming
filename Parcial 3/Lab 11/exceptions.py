class ErrorInventario(Exception):
    def __init__(self, mensaje="Error en la gestion del inventario."):
        super().__init__(mensaje)
class ProductoNoEncontrado(ErrorInventario):
    def __init__(self, mensaje="El producto no se encuentra en el inventario."):
        super().__init__(mensaje)
class CantidadInvalida(ErrorInventario):
    def __init__(self, mensaje="La cantidad solicitada es invalida."):
        super().__init__(mensaje)
class StockInsuficiente(ErrorInventario):
    def __init__(self, mensaje="No hay suficiente stock disponible."):
        super().__init__(mensaje)
