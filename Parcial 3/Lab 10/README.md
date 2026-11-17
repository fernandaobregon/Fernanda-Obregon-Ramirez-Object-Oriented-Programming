# Lab 10 — Automated Testing with pytest

**Asignatura:** Object-Oriented Programming (OOP)  
**Tema:** Software Quality Assurance and Unit Testing  
**Periodo:** SEPT–DIC 2026

## Objetivo

Desarrollar un módulo de perfiles para una aplicación móvil con programación orientada a objetos y comprobar su comportamiento mediante pruebas automatizadas con pytest.

## Archivos

- app_movil.py: clases PerfilMovil y PerfilPro, y excepciones de dominio.
- test_app_movil.py: 49 pruebas sobre estados iniciales, transacciones, valores no válidos, herencia y suscripciones.
- test.py: investigación sobre qué es pytest y cómo ejecutarlo.
- requirements.txt: dependencia de la práctica.
- evidencia_pytest_v.txt: resumen verificado de la ejecución de pruebas.

## Ejecutar desde PowerShell

1. Ubicarse en la carpeta Parcial 3/Lab 10.
2. Instalar pytest: python -m pip install -r requirements.txt
3. Ejecutar pruebas: python -m pytest -v

Si el comando python no existe, usar py -m pip y py -m pytest.

La guía admite un entorno virtual opcional.

## Requisitos verificados

- Excepciones: SuscripcionExpiradaError y PuntosInsuficientesError.
- PerfilMovil: username, gemas, racha_dias y notificaciones_activas.
- Encapsulación: propiedad gemas con validación de enteros no negativos.
- Métodos ganar_gemas() y gastar_gemas(), incluyendo errores esperados.
- Herencia: PerfilPro(PerfilMovil).
- Suscripción: es_pro, meses_suscripcion y descargar_contenido_offline().
- Fixture de pytest: @pytest.fixture.
- Aserciones: assert.
- Excepciones: pytest.raises.
- Casos límite: @pytest.mark.parametrize.
- Comprobación de herencia: isinstance.

## Evidencia

Se ejecutó python -m pytest -v en Python 3.13.5 y pytest 9.0.2:
**49 passed in 0.12s**.

Para entregar una captura de consola de Windows, ejecutar el comando y tomar una captura en PowerShell donde aparezcan los casos como PASSED.
