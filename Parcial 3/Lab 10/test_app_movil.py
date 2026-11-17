"""Pruebas unitarias del Lab 10 usando pytest.

Ejecutar desde esta carpeta con: python -m pytest -v
"""

import pytest

from app_movil import (
    PerfilMovil,
    PerfilPro,
    PuntosInsuficientesError,
    SuscripcionExpiradaError,
)


@pytest.fixture
def perfil():
    """Cada prueba recibe un objeto nuevo e independiente."""
    return PerfilMovil("fernanda")


def test_atributos_iniciales(perfil):
    assert perfil.username == "fernanda"
    assert perfil.gemas == 50
    assert perfil.racha_dias == 1
    assert perfil.notificaciones_activas is True


def test_atributos_personalizados():
    usuario = PerfilMovil("ana", gemas=10, racha_dias=7,
                         notificaciones_activas=False)
    assert usuario.username == "ana"
    assert usuario.gemas == 10
    assert usuario.racha_dias == 7
    assert usuario.notificaciones_activas is False


def test_aislamiento_del_fixture(perfil):
    perfil.ganar_gemas(20)
    assert perfil.gemas == 70


def test_fixture_comienza_con_saldo_original(perfil):
    assert perfil.gemas == 50


@pytest.mark.parametrize("gemas", [-1, -50, 1.5, "10", True])
def test_gemas_iniciales_invalidas(gemas):
    with pytest.raises(ValueError):
        PerfilMovil("ana", gemas=gemas)


def test_saldo_no_puede_modificarse_a_negativo(perfil):
    with pytest.raises(ValueError):
        perfil.gemas = -10
    assert perfil.gemas == 50


@pytest.mark.parametrize("cantidad, esperado", [(1, 51), (10, 60), (100, 150)])
def test_ganar_gemas_cantidades_validas(perfil, cantidad, esperado):
    assert perfil.ganar_gemas(cantidad) == esperado
    assert perfil.gemas == esperado


@pytest.mark.parametrize("cantidad", [0, -1, -20, 2.5, "5", True])
def test_ganar_gemas_cantidades_invalidas(perfil, cantidad):
    with pytest.raises(ValueError):
        perfil.ganar_gemas(cantidad)
    assert perfil.gemas == 50


@pytest.mark.parametrize("cantidad, esperado", [(1, 49), (15, 35), (50, 0)])
def test_gastar_gemas_con_saldo_suficiente(perfil, cantidad, esperado):
    assert perfil.gastar_gemas(cantidad) == esperado
    assert perfil.gemas == esperado


@pytest.mark.parametrize("cantidad", [0, -3, 2.2, "7", False])
def test_gastar_gemas_cantidades_invalidas(perfil, cantidad):
    with pytest.raises(ValueError):
        perfil.gastar_gemas(cantidad)
    assert perfil.gemas == 50


def test_gastar_mas_de_lo_disponible_lanza_excepcion(perfil):
    with pytest.raises(PuntosInsuficientesError):
        perfil.gastar_gemas(51)
    assert perfil.gemas == 50


def test_transacciones_consecutivas(perfil):
    assert perfil.ganar_gemas(25) == 75
    assert perfil.gastar_gemas(30) == 45
    assert perfil.gemas == 45


@pytest.mark.parametrize("nombre", ["", "   ", None, 123])
def test_username_invalido(nombre):
    with pytest.raises(ValueError):
        PerfilMovil(nombre)


@pytest.mark.parametrize("racha", [-1, 1.5, "5", True])
def test_racha_invalida(racha):
    with pytest.raises(ValueError):
        PerfilMovil("ana", racha_dias=racha)


def test_notificaciones_deben_ser_booleanas():
    with pytest.raises(ValueError):
        PerfilMovil("ana", notificaciones_activas="sí")


def test_perfil_pro_hereda_de_perfil_movil():
    pro = PerfilPro("fernanda", meses_suscripcion=3)
    assert isinstance(pro, PerfilPro)
    assert isinstance(pro, PerfilMovil)
    assert pro.gemas == 50
    assert pro.meses_suscripcion == 3
    assert pro.es_pro is True


def test_perfil_pro_hereda_operaciones_de_gemas():
    pro = PerfilPro("fernanda", gemas=25, meses_suscripcion=1)
    assert pro.ganar_gemas(15) == 40
    assert pro.gastar_gemas(5) == 35


@pytest.mark.parametrize("meses", [0, -1, 1.5, "3", True])
def test_meses_de_suscripcion_invalidos(meses):
    with pytest.raises(ValueError):
        PerfilPro("fernanda", meses_suscripcion=meses)


def test_descarga_offline_con_suscripcion_activa():
    pro = PerfilPro("fernanda", meses_suscripcion=2)
    mensaje = pro.descargar_contenido_offline()
    assert mensaje == "Contenido descargado para uso offline."
    assert pro.es_pro is True


def test_descarga_offline_suscripcion_expirada():
    pro = PerfilPro("fernanda", meses_suscripcion=1)
    pro.meses_suscripcion = 0  # Simula el vencimiento de la suscripcion.
    with pytest.raises(SuscripcionExpiradaError):
        pro.descargar_contenido_offline()
    assert pro.es_pro is False


def test_descarga_no_reactiva_una_suscripcion_expirada():
    pro = PerfilPro("fernanda", meses_suscripcion=1)
    pro.meses_suscripcion = 0
    with pytest.raises(SuscripcionExpiradaError):
        pro.descargar_contenido_offline()
    pro.meses_suscripcion = 1
    with pytest.raises(SuscripcionExpiradaError):
        pro.descargar_contenido_offline()
    assert pro.es_pro is False


def test_excepciones_personalizadas_son_excepciones():
    assert issubclass(PuntosInsuficientesError, Exception)
    assert issubclass(SuscripcionExpiradaError, Exception)
