from playwright.sync_api import Page

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    URL = "/checkout"

    def __init__(self, page: Page):
        super().__init__(page)
        self.address_heading = page.get_by_text("Address Details")
        self.review_heading = page.get_by_text("Review Your Order")
        self.comment_box = page.locator("textarea[name='message']")
        self.place_order_button = page.locator("a[href='/payment']")
        # payment page
        self.name_on_card = page.locator("[data-qa='name-on-card']")
        self.card_number = page.locator("[data-qa='card-number']")
        self.cvc = page.locator("[data-qa='cvc']")
        self.expiry_month = page.locator("[data-qa='expiry-month']")
        self.expiry_year = page.locator("[data-qa='expiry-year']")
        self.pay_button = page.locator("[data-qa='pay-button']")
        self.order_placed_heading = page.get_by_text("Order Placed!")

    def place_order(self, comment: str, card_holder: str):
        self.comment_box.fill(comment)
        self.place_order_button.click()
        self.name_on_card.fill(card_holder)
        self.card_number.fill("4111111111111111")  # dummy number, site only simulates payment
        self.cvc.fill("123")
        self.expiry_month.fill("12")
        self.expiry_year.fill("2030")
        self.pay_button.click()
