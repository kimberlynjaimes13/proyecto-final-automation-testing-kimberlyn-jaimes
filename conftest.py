import os
import re
from pathlib import Path
from datetime import datetime
from base64 import b64encode

import pytest
import pytest_html

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


# Fixture que prepara el navegador para ejecutar las pruebas
@pytest.fixture
def driver():
    # Configuramos las opciones de Chrome
    options = Options()

    # Si ejecutamos las pruebas en GitHub Actions, Chrome funciona sin abrir una ventana
    if os.getenv("CI") == "true":
        options.add_argument("--headless")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1920,1080")

    # Instalamos y configuramos ChromeDriver
    service = Service(ChromeDriverManager().install())

    driver = webdriver.Chrome(
        service=service,
        options=options
    )

    if os.getenv("CI") != "true":
        driver.maximize_window()

    # Entregamos el navegador a la prueba
    yield driver

    # Cerramos el navegador cuando termina la prueba
    driver.quit()


# Hook de pytest que permite tomar una captura automáticamente cuando una prueba falla
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    # Esperamos a que pytest genere el resultado
    resultado = yield
    reporte = resultado.get_result()

    # Solo tomamos capturas cuando falla la ejecución de la prueba, no durante setup o teardown
    if reporte.when != "call" or not reporte.failed:
        return

    # Buscamos el navegador utilizado por la prueba
    navegador = getattr(item, "funcargs", {}).get("driver")

    # Si no encontramos el navegador, no se hace la captura
    if navegador is None:
        return

    # Creamos la carpeta donde se guardarán las capturas
    carpeta_capturas = (
        Path(__file__).resolve().parent
        / "reports"
        / "screens"
    )

    carpeta_capturas.mkdir(
        parents=True,
        exist_ok=True
    )

    fecha_hora = datetime.now().strftime(
        "%Y%m%d_%H%M%S_%f"
    )

    # Limpiamos el nombre de la prueba, para utilizarlo en el archivo
    nombre_prueba = re.sub(
        r"[^A-Za-z0-9_.-]+",
        "_",
        item.name
    )

    # Definimos el nombre y la ubicación
    # de la captura
    ruta_captura = (
        carpeta_capturas
        / f"{fecha_hora}_{nombre_prueba}.png"
    )

    # Obtenemos los archivos adicionales del reporte
    extras = getattr(reporte, "extras", [])

    try:
        # Tomamos la captura de pantalla
        imagen_png = navegador.get_screenshot_as_png()

        ruta_captura.write_bytes(imagen_png)

        # Convertimos la imagen a Base64 para incluirla en el reporte HTML
        imagen_base64 = b64encode(
            imagen_png
        ).decode("ascii")

        # Agregamos la captura al reporte
        extras.append(
            pytest_html.extras.png(
                imagen_base64,
                name=ruta_captura.name
            )
        )

    except Exception as error:
        # Si ocurre un problema al guardar la captura, lo mostramos en el reporte
        extras.append(
            pytest_html.extras.text(
                f"No se pudo guardar la captura: {error}",
                name="Error de captura"
            )
        )

    # Actualizamos los archivos adicionales del reporte HTML
    reporte.extras = extras
