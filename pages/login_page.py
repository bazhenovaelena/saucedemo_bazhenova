from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from pages.products_page import ProductsPage


class LoginPage(BasePage):
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.NAME, "password")
    LOGIN_BUTTON = (By.ID, 'login-button')
    ERROR_MESSAGE = (By.CSS_SELECTOR, 'h3[data-test="error"]')
    CROSS_BUTTON = (By.CSS_SELECTOR, 'button[data-test="error-button"]')

    def open_login_page(self):
        self.driver.get('https://www.saucedemo.com/')
        return self

    def are_login_fields_present(self) -> bool:
        username_field = self.driver.find_element(*self.USERNAME)
        password_field = self.driver.find_element(*self.PASSWORD)
        return username_field.is_displayed() and password_field.is_displayed()

    def login(self, username, password):
        self.input(self.USERNAME, username)
        self.input(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)
        return ProductsPage(self.driver)

    def get_error_text(self):
        return self.driver.find_element(*self.ERROR_MESSAGE).text

    def click_cross_button(self):
        self.click(self.CROSS_BUTTON)
        return self

    def wait_error_disappeared(self):
        self.wait.until(
            EC.invisibility_of_element_located(self.ERROR_MESSAGE)
        )
