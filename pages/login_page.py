from playwright.sync_api import Page

from pages.base_page import BasePage


class LoginPage(BasePage):
    URL = "/login"

    def __init__(self, page: Page):
        super().__init__(page)
        self.login_heading = page.get_by_text("Login to your account")
        self.email_input = page.locator("[data-qa='login-email']")
        self.password_input = page.locator("[data-qa='login-password']")
        self.login_button = page.locator("[data-qa='login-button']")
        self.error_message = page.get_by_text("Your email or password is incorrect!")
        self.logged_in_label = page.locator("a:has-text('Logged in as')")
        self.logout_link = page.locator("a[href='/logout']")

    def open(self):
        super().open(self.URL)

    def login(self, email: str, password: str):
        self.email_input.fill(email)
        self.password_input.fill(password)
        self.login_button.click()

    def logout(self):
        self.logout_link.click()
