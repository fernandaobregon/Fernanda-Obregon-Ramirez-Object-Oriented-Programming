class SuscripcionExpiradaError(Exception):
    def __init__(self, mensaje="La suscripción ha expirado. Por favor, renueva tu suscripción para continuar usando la aplicación."):
        super().__init__(mensaje)


class PuntosInsuficientesError(Exception):
    def __init__(self, mensaje="No tienes suficientes gemas para realizar esta acción. Por favor, adquiere más gemas para continuar usando la aplicación."):
        super().__init__(mensaje)

class PerfilMovil:
    def __init__(self, username: str, gemas: int = 50, racha_dias: int = 1,
                 notificaciones_activas: bool = True):
        if gemas < 0:
            raise ValueError("Las gemas no pueden ser negativas.")
        self.username = username
        self.gemas = gemas
        self.racha_dias = racha_dias
        self.notificaciones_activas = notificaciones_activas

    def balance(self, cantidad: int):
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser estrictamente positiva.")

    def ganar_gemas(self, cantidad: int) -> int:
        self.balance(cantidad)
        self.gemas += cantidad
        return self.gemas

    def gastar_gemas(self, cantidad: int) -> int:
        self.balance(cantidad)
        if cantidad > self.gemas:
            raise PuntosInsuficientesError()
        self.gemas -= cantidad
        return self.gemas


class PerfilPro(PerfilMovil):
    def __init__(self, username: str, gemas: int = 50, racha_dias: int = 1,
                 notificaciones_activas: bool = True, meses_suscripcion: int = 1):
        super().__init__(username, gemas, racha_dias, notificaciones_activas)
        if meses_suscripcion <= 0:
            raise ValueError("Los meses de suscripción deben ser mayores a cero.")
        self.meses_suscripcion = meses_suscripcion
        self.es_pro = True

    def descargar_contenido_offline(self) -> str:
        if self.meses_suscripcion <= 0:
            self.es_pro = False
            raise SuscripcionExpiradaError()
        return "Contenido descargado para uso offline."