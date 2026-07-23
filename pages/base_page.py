from playwright.sync_api import Locator, Page


class BasePage:

    def __init__(self, page: Page) -> None:
        self.page = page

    def wait_page_loaded(self, timeout=30000) -> None:
        self.page.wait_for_load_state("domcontentloaded", timeout=timeout)

    def open(self, url: str) -> None:
        self.page.goto(url)
        self.wait_page_loaded()

    def fill_field(self, field: Locator, text: str) -> None:
        field.wait_for(state="visible", timeout=15000)
        field.clear()
        field.fill(text)

    def click_el(self, el: Locator) -> None:
        el.wait_for(state="visible", timeout=15000)
        el.click()
