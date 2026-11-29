
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutCompletePage:

    COMPLETE_MESSAGE = (By.CLASS_NAME, "complete-header")
    BACK_HOME_BUTTON = (By.ID, "back-to-products")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_confirmation_message(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.COMPLETE_MESSAGE)
        ).text

    def click_back_home(self):
        self.wait.until(
            EC.element_to_be_clickable(self.BACK_HOME_BUTTON)
        ).click()
