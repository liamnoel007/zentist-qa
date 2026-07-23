from playwright.sync_api import Page

from config import BASE_URL
from pages.base_page import BasePage


class MainPage(BasePage):
    """главная страница"""

    def __init__(self, page: Page) -> None:
        super().__init__(page)

        self.git_banner = page.locator("//img[@alt='Fork me on GitHub']")
        self.content_links = page.locator("#content a")
        self.form_auth_link = page.get_by_role("link", name="Form Authentication")

    def open(self) -> None:
        super().open(BASE_URL)

    def go_to_login_page(self):
        self.click_el(self.form_auth_link)
