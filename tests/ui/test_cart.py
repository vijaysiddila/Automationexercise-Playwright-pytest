import pytest
from playwright.sync_api import Page, expect

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.products_page import ProductsPage


# ---------------------------------------------------------------- guest user
@pytest.mark.smoke
def test_add_product_to_cart_shows_in_cart(products_page: ProductsPage, cart_page: CartPage, page: Page):
    name = products_page.product_names()[1]
    products_page.add_to_cart(1)
    products_page.go_to_cart_from_popup()
    expect(page).to_have_url(lambda url: "/view_cart" in url)
    expect(cart_page.item_names).to_contain_text(name)
    assert name in cart_page.get_item_names()


@pytest.mark.regression
def test_add_two_products_cart_has_two_rows(products_page: ProductsPage, cart_page: CartPage):
    products_page.add_to_cart(1)
    products_page.continue_shopping()
    products_page.add_to_cart(2)
    products_page.go_to_cart_from_popup()
    expect(cart_page.rows).to_have_count(2)


@pytest.mark.regression
def test_cart_total_equals_price_times_quantity(products_page: ProductsPage, cart_page: CartPage):
    products_page.open_product_details(2)
    products_page.add_from_details(quantity=3)
    products_page.go_to_cart_from_popup()

    assert cart_page.quantity_of(0) == 3
    assert cart_page.total_of(0) == cart_page.price_of(0) * 3


@pytest.mark.regression
def test_remove_product_from_cart(products_page: ProductsPage, cart_page: CartPage):
    products_page.add_to_cart(1)
    products_page.go_to_cart_from_popup()
    cart_page.delete_first_item()
    expect(cart_page.empty_cart_message).to_be_visible()


@pytest.mark.regression
def test_guest_checkout_asks_to_login(products_page: ProductsPage, cart_page: CartPage):
    products_page.add_to_cart(0)
    products_page.go_to_cart_from_popup()
    cart_page.proceed_to_checkout()
    expect(cart_page.checkout_modal).to_be_visible()
    expect(cart_page.checkout_modal).to_contain_text("Register / Login account to proceed on Checkout")


# ---------------------------------------------------------------- logged in user
@pytest.mark.regression
def test_logged_in_user_reaches_checkout_page(cart_with_product: Page):
    CartPage(cart_with_product).proceed_to_checkout()
    checkout = CheckoutPage(cart_with_product)
    expect(cart_with_product).to_have_url(lambda url: "/checkout" in url)
    expect(checkout.address_heading).to_be_visible()
    expect(checkout.review_heading).to_be_visible()


@pytest.mark.e2e
def test_logged_in_user_can_place_order(cart_with_product: Page, new_user: dict):
    CartPage(cart_with_product).proceed_to_checkout()
    checkout = CheckoutPage(cart_with_product)
    checkout.place_order(comment="Please deliver in the morning", card_holder=new_user["name"])
    expect(checkout.order_placed_heading).to_be_visible()
