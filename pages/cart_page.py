from playwright.sync_api import Page

from pages.base_page import BasePage
from utils.helpers import price_to_int


class CartPage(BasePage):
    URL = "/view_cart"

    def __init__(self, page: Page):
        super().__init__(page)
        self.rows = page.locator("#cart_info_table tbody tr")
        self.item_names = page.locator(".cart_description h4 a")
        self.item_prices = page.locator(".cart_price p")
        self.item_quantities = page.locator(".cart_quantity button")
        self.item_totals = page.locator(".cart_total_price")
        self.empty_cart_message = page.locator("#empty_cart")
        self.checkout_button = page.locator("a.check_out")
        self.checkout_modal = page.locator("#checkoutModal")

    def open(self):
        super().open(self.URL)

    def get_item_names(self) -> list[str]:
        return self.item_names.all_inner_texts()

    def price_of(self, index: int = 0) -> int:
        return price_to_int(self.item_prices.nth(index).inner_text())

    def quantity_of(self, index: int = 0) -> int:
        return int(self.item_quantities.nth(index).inner_text().strip())

    def total_of(self, index: int = 0) -> int:
        return price_to_int(self.item_totals.nth(index).inner_text())

    def delete_item(self, product_name: str):
        row = self.rows.filter(has_text=product_name)
        row.locator(".cart_quantity_delete").click()

    def delete_first_item(self):
        self.rows.first.locator(".cart_quantity_delete").click()

    def proceed_to_checkout(self):
        self.checkout_button.click()
