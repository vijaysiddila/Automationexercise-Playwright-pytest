import re

from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class ProductsPage(BasePage):
    URL = "/products"

    def __init__(self, page: Page):
        super().__init__(page)
        self.heading = page.locator(".features_items h2.title")
        self.product_cards = page.locator(".features_items .product-image-wrapper")
        self.search_input = page.locator("#search_product")
        self.search_button = page.locator("#submit_search")
        # add-to-cart pop-up
        self.cart_modal = page.locator("#cartModal")
        self.continue_shopping_button = page.locator("#cartModal button.close-modal")
        self.view_cart_link = page.locator("#cartModal a[href='/view_cart']")
        # sidebars
        self.brands_sidebar = page.locator(".brands_products, #brands_products").first
        self.category_sidebar = page.locator(".category-products")
        # product details page
        self.details_info = page.locator(".product-information")
        self.details_name = page.locator(".product-information h2")
        self.quantity_input = page.locator("#quantity")
        self.details_add_button = page.locator("button.cart")

    def open(self):
        super().open(self.URL)

    # ---------------------------------------------------------- list page
    def search(self, text: str):
        self.search_input.fill(text)
        self.search_button.click()

    def product_names(self) -> list[str]:
        return self.product_cards.locator(".productinfo p").all_inner_texts()

    def add_to_cart(self, index: int = 0):
        card = self.product_cards.nth(index)
        card.hover()
        card.locator(".product-overlay a.add-to-cart").click()
        expect(self.cart_modal).to_be_visible()

    def continue_shopping(self):
        self.continue_shopping_button.click()
        expect(self.cart_modal).to_be_hidden()

    def go_to_cart_from_popup(self):
        self.view_cart_link.click()

    def open_product_details(self, index: int = 0):
        self.product_cards.nth(index).locator("a[href*='/product_details/']").click()

    # ---------------------------------------------------------- details page
    def add_from_details(self, quantity: int = 1):
        self.quantity_input.fill(str(quantity))
        self.details_add_button.click()
        expect(self.cart_modal).to_be_visible()

    # ---------------------------------------------------------- filters
    def choose_category(self, parent: str, child: str):
        self.category_sidebar.get_by_role("link", name=parent).first.click()
        self.category_sidebar.get_by_role("link", name=child).first.click()

    def choose_brand(self, brand: str):
        self.brands_sidebar.get_by_role("link", name=brand).click()

    def verify_brand_page(self, brand: str):
        expect(self.page).to_have_url(re.compile(rf"/brand_products/{re.escape(brand)}"))
        expect(self.heading).to_contain_text(brand, ignore_case=True)
