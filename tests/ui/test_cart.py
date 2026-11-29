# Importamos las herramientas necesarias para leer los datos externos
import json
from pathlib import Path

# Importamos las clases necesarias para realizar las pruebas
from pages.login import LoginPage
from pages.inventory import InventoryPage
from pages.cart import CartPage

# Importamos nuestro logger
from utils.logger import obtener_logger


# Definimos la ubicación de los archivos JSON
DATA_FOLDER = Path(__file__).resolve().parents[2] / "data"

# Cargamos las credenciales del usuario válido
with (DATA_FOLDER / "ui_users.json").open(encoding="utf-8") as file:
    VALID_USER = json.load(file)["valid_user"]

# Cargamos los datos del producto
with (DATA_FOLDER / "ui_products.json").open(encoding="utf-8") as file:
    PRODUCT_DATA = json.load(file)["products"]["backpack"]


# Creamos el logger para las pruebas del carrito
logger = obtener_logger("pruebas_carrito")


# Prueba 1: verificar que se pueda ingresar al carrito
def test_open_cart(driver):

    logger.info("Inicio de prueba: ingresar al carrito")

    # Iniciamos sesión utilizando los datos del JSON
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(VALID_USER["username"], VALID_USER["password"])

    logger.info("Inicio de sesión realizado correctamente")

    # Agregamos el producto definido en el JSON
    inventory_page = InventoryPage(driver)
    inventory_page.add_product_to_cart(PRODUCT_DATA["id"])

    logger.info("Producto agregado al carrito")

    # Creamos el objeto de la página del carrito
    cart_page = CartPage(driver)

    # Ingresamos al carrito
    cart_page.open_cart()

    logger.info(f"URL actual: {driver.current_url}")

    # Verificamos que la URL corresponda al carrito
    assert "/cart.html" in driver.current_url

    logger.info("Prueba de ingreso al carrito finalizada correctamente")


# Prueba 2: verificar que el producto aparezca en el carrito
def test_cart_product(driver):

    logger.info("Inicio de prueba: verificar producto en el carrito")

    # Iniciamos sesión utilizando los datos del JSON
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(VALID_USER["username"], VALID_USER["password"])

    logger.info("Inicio de sesión realizado correctamente")

    inventory_page = InventoryPage(driver)
    inventory_page.add_product_to_cart(PRODUCT_DATA["id"])

    logger.info("Producto agregado al carrito")

    cart_page = CartPage(driver)

    cart_page.open_cart()
    products = cart_page.get_product_names()

    logger.info(f"Productos encontrados en el carrito: {products}")

    # Verificamos que el producto esperado esté dentro del carrito
    assert PRODUCT_DATA["name"] in products

    logger.info("Prueba de producto en el carrito finalizada correctamente")
