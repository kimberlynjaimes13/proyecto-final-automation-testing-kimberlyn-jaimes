
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutOverviewPage:

    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    SUBTOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    TAX = (By.CLASS_NAME, "summary_tax_label")
    TOTAL = (By.CLASS_NAME, "summary_total_label")
    FINISH_BUTTON = (By.ID, "finish")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_product_names(self):
        self.wait.until(EC.presence_of_element_located(self.PRODUCT_NAMES))
        products = self.driver.find_elements(*self.PRODUCT_NAMES)
        return [product.text for product in products]

    def get_subtotal(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.SUBTOTAL)
        ).text

    def get_tax(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.TAX)
        ).text

    def get_total(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.TOTAL)
        ).text

    def click_finish(self):
        self.wait.until(
            EC.element_to_be_clickable(self.FINISH_BUTTON)
        ).click()
