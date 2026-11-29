import json
from pathlib import Path

from pages.login import LoginPage
from pages.inventory import InventoryPage
from pages.cart import CartPage
from pages.checkout import CheckoutPage
from pages.checkout_overview import CheckoutOverviewPage
from pages.checkout_complete import CheckoutCompletePage

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utils.logger import obtener_logger

DATA_FOLDER = Path(__file__).resolve().parents[2] / "data"

with (DATA_FOLDER / "ui_users.json").open(encoding="utf-8") as file:
    VALID_USER = json.load(file)["valid_user"]

with (DATA_FOLDER / "ui_checkout.json").open(encoding="utf-8") as file:
    CHECKOUT_DATA = json.load(file)

CUSTOMER_DATA = CHECKOUT_DATA["customer_information"]
EXPECTED_VALUES = CHECKOUT_DATA["expected_values"]

# Cargamos los datos del producto
with (DATA_FOLDER / "ui_products.json").open(encoding="utf-8") as file:
    PRODUCT_DATA = json.load(file)["products"]["backpack"]


# Creamos el logger para las pruebas de checkout
logger = obtener_logger("pruebas_checkout")


def prepare_checkout(driver):

    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(VALID_USER["username"], VALID_USER["password"])

    inventory_page = InventoryPage(driver)
    inventory_page.add_product_to_cart(PRODUCT_DATA["id"])

    cart_page = CartPage(driver)
    cart_page.open_cart()


# Prueba 1: completar los datos del cliente
def test_checkout_customer_information(driver):

    logger.info("Inicio de prueba: completar datos del cliente")

    prepare_checkout(driver)

    logger.info("Ingreso a la sección de checkout")

    cart_page = CartPage(driver)
    cart_page.click_checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.fill_customer_information(
        CUSTOMER_DATA["first_name"],
        CUSTOMER_DATA["last_name"],
        CUSTOMER_DATA["postal_code"]
    )
    checkout_page.click_continue()

    WebDriverWait(driver, 10).until(
        EC.url_contains(EXPECTED_VALUES["checkout_overview_url"])
    )

    assert EXPECTED_VALUES["checkout_overview_url"] in driver.current_url

    logger.info("Datos del cliente completados correctamente")
    logger.info("Prueba de datos del cliente finalizada correctamente")


# Prueba 2: intentar continuar sin ingresar el nombre
def test_checkout_without_first_name(driver):

    logger.info("Inicio de prueba: checkout sin ingresar nombre")

    prepare_checkout(driver)

    cart_page = CartPage(driver)
    cart_page.click_checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.fill_customer_information(
        "",
        CUSTOMER_DATA["last_name"],
        CUSTOMER_DATA["postal_code"]
    )
    checkout_page.click_continue()

    error_message = checkout_page.get_error_message()

    logger.info(f"Mensaje de error obtenido: {error_message}")

    assert error_message == EXPECTED_VALUES["checkout_error_without_first_name"]

    logger.info("El sistema mostró el error esperado")
    logger.info("Prueba de checkout sin nombre finalizada correctamente")


# Prueba 3: completar el proceso de compra
def test_complete_purchase(driver):

    logger.info("Inicio de prueba: completar proceso de compra")

    prepare_checkout(driver)

    cart_page = CartPage(driver)
    product_names = cart_page.get_product_names()

    assert PRODUCT_DATA["name"] in product_names

    logger.info("Producto verificado en el carrito")

    cart_page.click_checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.fill_customer_information(
        CUSTOMER_DATA["first_name"],
        CUSTOMER_DATA["last_name"],
        CUSTOMER_DATA["postal_code"]
    )
    checkout_page.click_continue()

    # Esperamos que se muestre el resumen de compra
    WebDriverWait(driver, 10).until(
        EC.url_contains(EXPECTED_VALUES["checkout_overview_url"])
    )

    overview_page = CheckoutOverviewPage(driver)

    # Verificamos los productos del resumen
    overview_products = overview_page.get_product_names()
    assert PRODUCT_DATA["name"] in overview_products

    logger.info("Producto verificado en el resumen de compra")

    # Obtenemos los importes de la compra
    subtotal = overview_page.get_subtotal()
    tax = overview_page.get_tax()
    total = overview_page.get_total()

    # Verificamos los importes esperados definidos en el JSON
    assert EXPECTED_VALUES["subtotal"] in subtotal
    assert EXPECTED_VALUES["tax"] in tax
    assert EXPECTED_VALUES["total"] in total

    logger.info(
        f"Importes verificados: subtotal {subtotal}, "
        f"impuestos {tax}, total {total}"
    )

    overview_page.click_finish()

    WebDriverWait(driver, 10).until(
        EC.url_contains(EXPECTED_VALUES["checkout_complete_url"])
    )

    complete_page = CheckoutCompletePage(driver)
    confirmation_message = complete_page.get_confirmation_message()

    # Verificamos que la compra haya finalizado correctamente
    assert confirmation_message == EXPECTED_VALUES["confirmation_message"]

    logger.info("Compra finalizada correctamente")
    logger.info("Prueba de proceso de compra finalizada correctamente")
