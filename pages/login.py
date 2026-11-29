
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:

    URL = "https://www.saucedemo.com/"

    USERNAME_FIELD = (By.ID, "user-name")
    PASSWORD_FIELD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, '[data-test="error"]')

    def __init__(self, driver):
        self.driver = driver

        self.wait = WebDriverWait(driver, 10)

    def open(self):
       
        self.driver.get(self.URL)

        self.wait.until(
            EC.visibility_of_element_located(self.USERNAME_FIELD)
        )

    def login(self, username, password):
       
        self.wait.until(
            EC.visibility_of_element_located(self.USERNAME_FIELD)
        ).send_keys(username)

        
        self.wait.until(
            EC.visibility_of_element_located(self.PASSWORD_FIELD)
        ).send_keys(password)

        
        self.wait.until(
            EC.element_to_be_clickable(self.LOGIN_BUTTON)
        ).click()

    def get_error_message(self):
        # Esperamos a que aparezca el mensaje de error y obtenemos su texto
        return self.wait.until(
            EC.visibility_of_element_located(self.ERROR_MESSAGE)
        ).text
