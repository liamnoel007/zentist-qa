from playwright.sync_api import expect
import pytest

from config import PASSWORD, USERNAME
from pages.login_page import LoginPage
from pages.secure_page import SecurePage


@pytest.mark.parametrize(
    "username, password, error_message",
    [
        ("wrong_user", "SuperSecretPassword!", "Your username is invalid!"),
        ("tomsmith", "wrong_password", "Your password is invalid!"),
        ("", "", "Your username is invalid!"),
        ("tomsmith", "", "Your password is invalid!"),
    ],
)
def test_login_with_invalid_creds(
    login_page: LoginPage, username: str, password: str, error_message: str
) -> None:

    login_page.open()

    login_page.login(username, password)

    expect(login_page.page).to_have_url(login_page.url)
    expect(login_page.error_message).to_contain_text(error_message)
    expect(login_page.logout_btn).to_have_count(0)


def test_succes_login_and_logout(
    login_page: LoginPage, secure_page: SecurePage
) -> None:

    login_page.open()

    login_page.login(USERNAME, PASSWORD)

    expect(secure_page.page).to_have_url(secure_page.url)
    expect(secure_page.page).to_have_title("The Internet")
    expect(secure_page.heading).to_have_text("Secure Area")
    expect(secure_page.content).to_contain_text("Welcome to the Secure Area")
    expect(secure_page.message).to_contain_text("You logged into a secure area!")
    expect(secure_page.logout_btn).to_be_visible()

    secure_page.logout()

    expect(login_page.page).to_have_url(login_page.url)
    expect(login_page.error_message).to_contain_text(
        "You logged out of the secure area!"
    )
