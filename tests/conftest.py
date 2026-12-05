"""Configuración compartida por los tests."""

import logging
from pathlib import Path

import pytest

from utils.browser import crear_driver

CARPETA_EVIDENCIAS = Path("reports/evidencias")
CARPETA_EVIDENCIAS.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename="reports/ejecucion.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


@pytest.fixture
def driver():
    """Abre un navegador para cada test y lo cierra al terminar."""
    navegador = crear_driver()
    yield navegador
    navegador.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Guarda una captura cuando un test falla durante su ejecución."""
    resultado = yield
    reporte = resultado.get_result()

    if reporte.when == "call" and reporte.failed:
        navegador = item.funcargs.get("driver")
        if navegador:
            nombre = item.name.replace("/", "_")
            ruta = CARPETA_EVIDENCIAS / f"{nombre}.png"
            navegador.save_screenshot(str(ruta))
            logging.error("Falló %s. Captura guardada en %s", item.name, ruta)
