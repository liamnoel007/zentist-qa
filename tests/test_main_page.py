from playwright.sync_api import expect

from pages.main_page import MainPage


def test_main_page(main_page: MainPage) -> None:

    main_page.open()

    expect(main_page.page).to_have_title("The Internet")
    expect(main_page.git_banner).to_be_attached()
    expect(main_page.content_links).to_have_count(44)
