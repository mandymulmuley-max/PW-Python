import pytest
from playwright.sync_api import expect, Page

from loginpage import LoginPage
from homepage import HomePage
from cartpage import CartPage

@pytest.mark.parametrize("Username,passowrd, product_name", [
    ("pavanol", "test@123", "samsung galaxy s6"),
])

def test_user_can_login_and_add_product_to_cart(page:Page,username, password, product_name):
    page.goto("https://www.demoblaze.com/")

    login_page=LoginPage(page)
    login_page.click_login_link()
    login_page.enter_username(username)
    login_page.enter_password(password)
    login_page.click_login_button()

    home_page=HomePage(page)
    home_page.add_product_to_cart(product_name)
    home_page.goto_cart()

    cart_page=CartPage(page)
    product_in_cart=cart_page.check_product_in_cart(product_name)

    expect(product_in_cart).to_be_visible()




