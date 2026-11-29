
from selenium.webdriver.common.by import By

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage:

    FIRST_NAME_FIELD = (By.ID, "first-name")
    LAST_NAME_FIELD = (By.ID, "last-name")
    POSTAL_CODE_FIELD = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    ERROR_MESSAGE = (By.CSS_SELECTOR, '[data-test="error"]')

    def __init__(self, driver):
        self.driver = driver

    
        self.wait = WebDriverWait(driver, 10)

    def fill_customer_information(self, first_name, last_name, postal_code):
      
        self.wait.until(
            EC.visibility_of_element_located(self.FIRST_NAME_FIELD)
        ).send_keys(first_name)

        self.wait.until(
            EC.visibility_of_element_located(self.LAST_NAME_FIELD)
        ).send_keys(last_name)

        self.wait.until(
            EC.visibility_of_element_located(self.POSTAL_CODE_FIELD)
        ).send_keys(postal_code)

    def click_continue(self):
         self.wait.until(
            EC.element_to_be_clickable(self.CONTINUE_BUTTON)
        ).click()

    def get_error_message(self):
          return self.wait.until(
            EC.visibility_of_element_located(self.ERROR_MESSAGE)
        ).text
