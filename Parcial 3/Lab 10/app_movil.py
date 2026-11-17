"""Modelo orientado a objetos para administrar perfiles de una aplicacion movil.

Laboratorio 10: pruebas automatizadas con pytest.
"""


class SuscripcionExpiradaError(Exception):
    """Error al intentar utilizar contenido exclusivo sin suscripcion vigente."""

    def __init__(self, mensaje="La suscripción ha expirado. Renueva tu suscripción."):
        super().__init__(mensaje)


class PuntosInsuficientesError(Exception):
    """Error al intentar gastar mas gemas de las disponibles."""

    def __init__(self, mensaje="No tienes suficientes gemas para realizar esta acción."):
        super().__init__(mensaje)


class PerfilMovil:
    """Perfil basico con saldo de gemas y preferencias de usuario."""

    def __init__(
        self,
        username: str,
        gemas: int = 50,
        racha_dias: int = 1,
        notificaciones_activas: bool = True,
    ):
        if not isinstance(username, str) or not username.strip():
            raise ValueError("El nombre de usuario debe ser una cadena no vacía.")
        if type(racha_dias) is not int or racha_dias < 0:
            raise ValueError("La racha debe ser un entero no negativo.")
        if type(notificaciones_activas) is not bool:
            raise ValueError("Las notificaciones deben ser True o False.")

        self.username = username
        self.gemas = gemas
        self.racha_dias = racha_dias
        self.notificaciones_activas = notificaciones_activas

    @property
    def gemas(self) -> int:
        """Saldo protegido mediante una propiedad (encapsulacion)."""
        return self._gemas

    @gemas.setter
    def gemas(self, valor: int) -> None:
        if type(valor) is not int or valor < 0:
            raise ValueError("Las gemas deben ser un entero no negativo.")
        self._gemas = valor

    @staticmethod
    def balance(cantidad: int) -> None:
        """Valida que una transaccion solicite una cantidad entera positiva."""
        if type(cantidad) is not int or cantidad <= 0:
            raise ValueError("La cantidad debe ser un entero estrictamente positivo.")

    def ganar_gemas(self, cantidad: int) -> int:
        """Suma gemas y devuelve el saldo actualizado."""
        self.balance(cantidad)
        self.gemas += cantidad
        return self.gemas

    def gastar_gemas(self, cantidad: int) -> int:
        """Resta gemas si hay saldo suficiente y devuelve el saldo final."""
        self.balance(cantidad)
        if cantidad > self.gemas:
            raise PuntosInsuficientesError()
        self.gemas -= cantidad
        return self.gemas


class PerfilPro(PerfilMovil):
    """Perfil con funciones de suscripcion, heredando el perfil basico."""

    def __init__(
        self,
        username: str,
        gemas: int = 50,
        racha_dias: int = 1,
        notificaciones_activas: bool = True,
        meses_suscripcion: int = 1,
    ):
        super().__init__(username, gemas, racha_dias, notificaciones_activas)
        if type(meses_suscripcion) is not int or meses_suscripcion <= 0:
            raise ValueError("Los meses de suscripción deben ser un entero mayor a cero.")
        self.meses_suscripcion = meses_suscripcion
        self.es_pro = True

    def descargar_contenido_offline(self) -> str:
        """Confirma la descarga o lanza una excepcion si expiro el acceso Pro."""
        if self.meses_suscripcion <= 0 or not self.es_pro:
            self.es_pro = False
            raise SuscripcionExpiradaError()
        return "Contenido descargado para uso offline."
