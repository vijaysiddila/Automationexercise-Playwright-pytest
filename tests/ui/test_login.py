import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage


@pytest.mark.smoke
def test_login_page_is_visible(login_page: LoginPage):
    expect(login_page.email_input).to_be_visible()
    expect(login_page.password_input).to_be_visible()
    expect(login_page.login_button).to_be_visible()


@pytest.mark.smoke
def test_login_with_valid_credentials(login_page: LoginPage, new_user: dict):
    login_page.login(new_user["email"], new_user["password"])
    expect(login_page.logged_in_label).to_contain_text(new_user["name"])


@pytest.mark.regression
def test_login_with_wrong_password_shows_error(login_page: LoginPage, new_user: dict):
    login_page.login(new_user["email"], "WrongPassword@1")
    expect(login_page.error_message).to_be_visible()


@pytest.mark.regression
def test_login_with_unregistered_email_shows_error(login_page: LoginPage):
    login_page.login("nobody_registered_here@example.com", "Test@12345")
    expect(login_page.error_message).to_be_visible()


@pytest.mark.regression
def test_login_with_empty_email_is_blocked(login_page: LoginPage):
    login_page.login("", "Test@12345")
    assert login_page.email_input.evaluate("el => el.validationMessage") != ""
    expect(login_page.logged_in_label).to_be_hidden()


@pytest.mark.regression
def test_logout_returns_to_login_page(login_page: LoginPage, new_user: dict):
    login_page.login(new_user["email"], new_user["password"])
    expect(login_page.logged_in_label).to_be_visible()
    login_page.logout()
    expect(login_page.page).to_have_url(lambda url: "/login" in url)
    expect(login_page.login_heading).to_be_visible()
