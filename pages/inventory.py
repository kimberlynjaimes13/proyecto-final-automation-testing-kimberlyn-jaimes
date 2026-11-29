
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:

    PAGE_TITLE = (By.CLASS_NAME, "title")
    INVENTORY_ITEMS = (By.CLASS_NAME, "inventory_item")
    CART_BADGE = (By.CSS_SELECTOR, '[data-test="shopping-cart-badge"]')

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_page_title(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.PAGE_TITLE)
        ).text

    def get_products(self):
        self.wait.until(
            EC.presence_of_element_located(self.INVENTORY_ITEMS)
        )
        return self.driver.find_elements(*self.INVENTORY_ITEMS)

    def add_product_to_cart(self, product_id):
        button_locator = (
            By.CSS_SELECTOR,
            f'[data-test="add-to-cart-{product_id}"]'
        )

        self.wait.until(
            EC.element_to_be_clickable(button_locator)
        ).click()

        remove_button_locator = (
            By.CSS_SELECTOR,
            f'[data-test="remove-{product_id}"]'
        )

        self.wait.until(
            EC.visibility_of_element_located(remove_button_locator)
        )

        self.wait.until(
            EC.visibility_of_element_located(self.CART_BADGE)
        )

    def get_cart_count(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.CART_BADGE)
        ).text
