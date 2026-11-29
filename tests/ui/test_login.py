import json
from pathlib import Path

import pytest

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login import LoginPage

from utils.logger import obtener_logger


logger = obtener_logger("pruebas_login")


DATA_FILE = Path(__file__).resolve().parents[2] / "data" / "ui_users.json"

with DATA_FILE.open(encoding="utf-8") as file:
    LOGIN_CASES = json.load(file)["login_cases"]

@pytest.mark.parametrize(
    "login_case",
    LOGIN_CASES,
    ids=[case["id"] for case in LOGIN_CASES]
)
def test_login(driver, login_case):

    logger.info(
        f"Inicio de prueba de login: {login_case['id']}"
    )

    # Creamos el objeto de la página de login
    login_page = LoginPage(driver)

    login_page.open()

    logger.info("Página de login abierta")

    login_page.login(
        login_case["username"],
        login_case["password"]
    )

    logger.info("Credenciales ingresadas")

    if login_case["expected_result"] == "success":

        WebDriverWait(driver, 10).until(
            EC.url_contains("inventory.html")
        )

        # Comprobamos que el acceso haya sido exitoso
        assert "inventory.html" in driver.current_url

        logger.info("Login exitoso: acceso al catálogo de productos")

    else:

        # Obtenemos el mensaje de error que muestra la página
        mensaje_error = login_page.get_error_message()

        assert mensaje_error == login_case["expected_message"]

        logger.info("Login rechazado: mensaje de error validado")

    logger.info(
        f"Prueba de login finalizada correctamente: {login_case['id']}"
    )
