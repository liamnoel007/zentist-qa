import pytest
from playwright.sync_api import (
    Browser,
    BrowserContext,
    Page,
    ViewportSize,
    sync_playwright,
)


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
