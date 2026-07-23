from playwright.sync_api import Page

from config import BASE_URL
from pages.base_page import BasePage


class SecurePage(BasePage):
    """защищенная страница авторизованного юзера"""

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.url = f"{BASE_URL}/secure"

        self.heading = page.get_by_role(
            "heading",
            name="Secure Area",
            exact=True,
        )

        self.content = page.locator("#content")
        self.message = page.locator("#flash")
        self.logout_btn = page.locator("a[href='/logout']")

    def logout(self) -> None:
        self.click_el(self.logout_btn)
