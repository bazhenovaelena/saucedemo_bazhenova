from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select

from pages.base_page import BasePage
from pages.cart_page import CartPage


class ProductsPage(BasePage):
    PRODUCTS = (By.CSS_SELECTOR, '.inventory_item')
    PRODUCT_NAME = (By.CSS_SELECTOR, '.inventory_item_name')
    ADD_TO_CART = (By.CSS_SELECTOR, "button[id^='add-to-cart']")
    CART_BUTTON = (By.XPATH, '//a[@class="shopping_cart_link"]')
    CART_COUNTER = (By.CSS_SELECTOR, "span.shopping_cart_badge")
    SORTING_SELECT = (By.CSS_SELECTOR, "select.product_sort_container")
    REMOVE_BUTTON = (By.CSS_SELECTOR, "button[id^='remove']")
    TITLE = (By.CSS_SELECTOR, "span.title")

    def add_to_cart(self, product_name):
        products = self.driver.find_elements(*self.PRODUCTS)
        for product in products:
            name = product.find_element(*self.PRODUCT_NAME).text
            if name == product_name:
                product.find_element(*self.ADD_TO_CART).click()
                return self
        raise ValueError('Product not found')

    def go_to_cart(self):
        self.click(self.CART_BUTTON)
        return CartPage(self.driver)

    def get_product_count(self):
        self.wait.until(EC.presence_of_element_located(self.PRODUCTS))
        return len(self.driver.find_elements(*self.PRODUCTS))

    def get_sort_options_count(self):
        select_element = self.wait.until(
            EC.presence_of_element_located(self.SORTING_SELECT))
        return len(Select(select_element).options)

    def get_title_text(self):
        self.wait.until(EC.visibility_of_element_located(self.TITLE))
        return self.driver.find_element(*self.TITLE).text

    def get_cart_counter_text(self):
        counter = self.wait.until(EC.visibility_of_element_located(self.CART_COUNTER))
        return counter.text

    def is_remove_button_shown(self, product_name):
        products = self.driver.find_elements(*self.PRODUCTS)
        for product in products:
            name = product.find_element(*self.PRODUCT_NAME).text
            if name == product_name:
                remove_btn = product.find_element(*self.REMOVE_BUTTON)
                return remove_btn.is_displayed()
        return False
