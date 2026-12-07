from playwright.sync_api import Page


class BasePage:
    """Every page object inherits this. Paths are relative because
    base_url is set in pytest.ini."""

    def __init__(self, page: Page):
        self.page = page

    def open(self, path: str = "/"):
        self.page.goto(path)
