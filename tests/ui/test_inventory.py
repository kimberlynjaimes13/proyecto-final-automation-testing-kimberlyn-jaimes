import json
from pathlib import Path

from pages.login import LoginPage
from pages.inventory import InventoryPage
from utils.logger import obtener_logger

DATA_FOLDER = Path(__file__).resolve().parents[2] / "data"

with (DATA_FOLDER / "ui_users.json").open(encoding="utf-8") as file:
    VALID_USER = json.load(file)["valid_user"]

with (DATA_FOLDER / "ui_products.json").open(encoding="utf-8") as file:
    PRODUCT_DATA = json.load(file)

logger = obtener_logger("pruebas_inventario")


# Prueba 1: verificar que el catálogo cargue correctamente
def test_inventory_title(driver):

    logger.info("Inicio de prueba: verificar título del catálogo")

    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(VALID_USER["username"], VALID_USER["password"])

    logger.info("Inicio de sesión realizado correctamente")

    inventory_page = InventoryPage(driver)

    page_title = inventory_page.get_page_title()

    logger.info(f"Título del catálogo obtenido: {page_title}")

    assert page_title == PRODUCT_DATA["catalog"]["expected_title"]

    logger.info("Prueba de título del catálogo finalizada correctamente")


# Prueba 2: verificar que los productos estén visibles
def test_products_displayed(driver):

    logger.info("Inicio de prueba: verificar productos visibles")

    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(VALID_USER["username"], VALID_USER["password"])

    logger.info("Inicio de sesión realizado correctamente")

    inventory_page = InventoryPage(driver)

    products = inventory_page.get_products()

    logger.info(f"Cantidad de productos encontrados: {len(products)}")

    assert len(products) >= PRODUCT_DATA["catalog"]["minimum_products"]

    for product in products:
        assert product.is_displayed()

    logger.info("Todos los productos están visibles")
    logger.info("Prueba de productos visibles finalizada correctamente")


# Prueba 3: verificar que se pueda agregar un producto al carrito
def test_add_product_to_cart(driver):

    logger.info("Inicio de prueba: agregar producto al carrito")

    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(VALID_USER["username"], VALID_USER["password"])

    logger.info("Inicio de sesión realizado correctamente")

    inventory_page = InventoryPage(driver)
    product_id = PRODUCT_DATA["products"]["backpack"]["id"]
    inventory_page.add_product_to_cart(product_id)

    logger.info("Producto agregado al carrito")

    cart_count = inventory_page.get_cart_count()

    logger.info(f"Cantidad de productos en el carrito: {cart_count}")

    assert cart_count == "1"

    logger.info("Prueba de agregar producto al carrito finalizada correctamente")