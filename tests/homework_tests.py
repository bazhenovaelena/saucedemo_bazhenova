import pytest

from pages.login_page import LoginPage
from pages.products_page import ProductsPage


def test_login_fields_exist(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    assert login_page.are_login_fields_present()


def test_successful_login_url(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    products_page = login_page.login("standard_user", "secret_sauce")
    assert "inventory.html" in driver.current_url


@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        ("standard_user", "secret",
         "Epic sadface: Username and password do not match any user in this service"),
        ("standard", "secret_sauce",
         "Epic sadface: Username and password do not match any user in this service"),
        ("", "secret_sauce",
         "Epic sadface: Username is required"),
        ("standard_user", "",
         "Epic sadface: Password is required"),
    ], )
def test_login_negative(driver, username, password, expected_error):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login(username, password)
    error_message = login_page.get_error_text()
    assert error_message.strip() == expected_error


def test_cross_button(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login("standard_user", "secret_sauce")
    login_page.click_cross_button()
    login_page.wait_error_disappeared()


def test_products_page_has_title(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    products_page = login_page.login("standard_user", "secret_sauce")
    assert products_page.get_title_text().strip().upper() == "PRODUCTS"


def test_all_products_are_represented(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login("standard_user", "secret_sauce")
    products_page = ProductsPage(driver)
    assert products_page.get_product_count() == 6, "На странице не 6 товаров!"


def test_sorting_options(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    products_page = login_page.login("standard_user", "secret_sauce")
    options_count = products_page.get_sort_options_count()
    assert options_count == 4


def test_see_backpack_in_cart(driver):
    # 1. Заходим и логинимся
    login_page = LoginPage(driver)
    login_page.open_login_page()
    products_page = login_page.login("standard_user", "secret_sauce")
    products_page.add_to_cart("Sauce Labs Backpack")
    cart_page = products_page.go_to_cart()
    assert "Backpack" in driver.page_source


def test_counter_add_1_item(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    products_page = login_page.login("standard_user", "secret_sauce")
    products_page.add_to_cart("Sauce Labs Backpack")
    counter_text = products_page.get_cart_counter_text()
    assert counter_text == "1"


def test_add_to_cart_changes_button_to_remove(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    products_page = login_page.login("standard_user", "secret_sauce")
    products_page.add_to_cart("Sauce Labs Backpack")
    assert products_page.is_remove_button_shown("Sauce Labs Backpack")
