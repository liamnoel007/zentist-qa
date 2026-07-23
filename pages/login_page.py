from playwright.sync_api import Page

from config import BASE_URL
from pages.base_page import BasePage


class LoginPage(BasePage):
    """страница входа"""

    def __init__(self, page: Page) -> None:
        super().__init__(page)

        self.url = f"{BASE_URL}/login"

        self.username_field = page.get_by_label("Username", exact=True)
        self.password_field = page.get_by_label("Password", exact=True)

        self.login_btn = page.locator("button[type='submit']")
        self.error_message = page.locator("#flash")
        self.logout_btn = page.locator("a[href='/logout']")

    def open(self) -> None:
        super().open(self.url)

    def enter_username(self, username: str) -> None:
        self.fill_field(self.username_field, username)

    def enter_password(self, password: str) -> None:
        self.fill_field(self.password_field, password)

    def click_login_btn(self) -> None:
        self.click_el(self.login_btn)

    def login(self, username: str, password: str) -> None:
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_btn()
