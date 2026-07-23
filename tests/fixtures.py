import pytest
from playwright.sync_api import (
    Browser,
    BrowserContext,
    Page,
    ViewportSize,
    sync_playwright,
)

from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.secure_page import SecurePage


@pytest.fixture(scope="session")
def browser():
    """один боаузер для всей сессии"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, args=["--no-sandbox"])
        try:
            yield browser
        finally:
            browser.close()


@pytest.fixture
def context(browser: Browser):
    """новый контекст для каждого теста"""
    context = browser.new_context(viewport=ViewportSize(width=1920, height=1080))
    context.set_default_timeout(30000)
    context.set_default_navigation_timeout(40000)
    try:
        yield context
    finally:
        context.close()


@pytest.fixture(scope="function")
def page(context: BrowserContext):
    """новая страница для каждого теста"""
    page = context.new_page()
    try:
        yield page
    finally:
        page.close()


@pytest.fixture
def main_page(page: Page) -> MainPage:
    return MainPage(page)


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)


@pytest.fixture
def secure_page(page: Page) -> SecurePage:
    return SecurePage(page)
