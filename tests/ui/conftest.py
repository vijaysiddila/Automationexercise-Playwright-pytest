"""
UI-only fixtures.

block_ads           -> blocks ad requests so popups don't cover buttons (runs automatically)
login_page          -> LoginPage object, opened
signup_page         -> SignUpPage object, opened on the 'New User Signup' form
products_page       -> ProductsPage object, opened on /products
cart_page           -> CartPage object (not opened)
logged_in_page      -> browser page already logged in as new_user
add_to_cart         -> helper: add_to_cart(0) adds the 1st product (logged in user)
cart_with_product   -> logged-in page with 1 product in the cart, opened on /view_cart
"""
import pytest
from playwright.sync_api import Page, expect

from pages.cart_page import CartPage
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.signup_page import SignUpPage


@pytest.fixture(autouse=True)
def block_ads(page: Page):
    """The site shows Google ads that can cover buttons. Block them."""
    for pattern in ["**/*googlesyndication*", "**/*doubleclick*", "**/*adservice*"]:
        page.route(pattern, lambda route: route.abort())


# ---------------------------------------------------------------- page objects
@pytest.fixture
def login_page(page: Page) -> LoginPage:
    login = LoginPage(page)
    login.open()
    expect(login.login_heading).to_be_visible()
    return login


@pytest.fixture
def signup_page(page: Page) -> SignUpPage:
    signup = SignUpPage(page)
    signup.open()
    expect(signup.signup_heading).to_be_visible()
    return signup


@pytest.fixture
def products_page(page: Page) -> ProductsPage:
    products = ProductsPage(page)
    products.open()
    expect(products.heading).to_contain_text("All Products", ignore_case=True)
    return products


@pytest.fixture
def cart_page(page: Page) -> CartPage:
    return CartPage(page)


# ---------------------------------------------------------------- logged in user
@pytest.fixture
def logged_in_page(page: Page, new_user: dict) -> Page:
    login = LoginPage(page)
    login.open()
    login.login(new_user["email"], new_user["password"])
    expect(login.logged_in_label).to_contain_text(new_user["name"])
    return page


@pytest.fixture
def add_to_cart(logged_in_page: Page):
    """add_to_cart(0) adds the 1st product, add_to_cart(2) the 3rd, and so on."""
    products = ProductsPage(logged_in_page)

    def _add(product_index: int = 0) -> None:
        products.open()
        products.add_to_cart(product_index)
        products.continue_shopping()

    return _add


@pytest.fixture
def cart_with_product(logged_in_page: Page, add_to_cart) -> Page:
    add_to_cart(0)
    CartPage(logged_in_page).open()
    expect(CartPage(logged_in_page).rows).to_have_count(1)
    return logged_in_page
