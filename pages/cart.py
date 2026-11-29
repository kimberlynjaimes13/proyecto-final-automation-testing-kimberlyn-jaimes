
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:

    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")
    CART_PRODUCTS = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open_cart(self):
        self.wait.until(
            EC.element_to_be_clickable(self.CART_ICON)
        ).click()

        self.wait.until(
            EC.visibility_of_element_located(self.CHECKOUT_BUTTON)
        )

    def get_product_names(self):
        self.wait.until(
            EC.presence_of_element_located(self.CART_PRODUCTS)
        )

        products = self.driver.find_elements(*self.CART_PRODUCTS)

        return [product.text for product in products]

    def click_checkout(self):
        self.wait.until(
            EC.element_to_be_clickable(self.CHECKOUT_BUTTON)
        ).click()
