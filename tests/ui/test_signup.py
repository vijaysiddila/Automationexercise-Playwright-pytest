import pytest
from playwright.sync_api import expect

from pages.signup_page import SignUpPage

def validation_message(locator) -> str:
    """The browser's built-in message for an invalid / empty required field."""
    return locator.evaluate("el => el.validationMessage")


@pytest.mark.smoke
def test_signup_form_is_visible(signup_page: SignUpPage):
    expect(signup_page.new_username).to_be_visible()
    expect(signup_page.new_email).to_be_visible()
    expect(signup_page.sign_up_button).to_be_visible()


@pytest.mark.smoke
def test_signup_with_valid_data_creates_account(signup_page: SignUpPage, user_data: dict):
    signup_page.register_new_account(user_data)
    expect(signup_page.account_created_heading).to_be_visible()
    signup_page.continue_button.click()
    expect(signup_page.page.get_by_text(f"Logged in as {user_data['name']}")).to_be_visible()


@pytest.mark.regression
@pytest.mark.parametrize("gender", ["male", "female"])
def test_signup_with_each_gender(signup_page: SignUpPage, user_data: dict, gender: str):
    signup_page.register_new_account(user_data, gender=gender)
    expect(signup_page.account_created_heading).to_be_visible()


@pytest.mark.regression
def test_account_information_page_keeps_name_and_email(signup_page: SignUpPage, user_data: dict):
    signup_page.new_user_signup(user_data["name"], user_data["email"])
    expect(signup_page.account_info_heading).to_be_visible()
    expect(signup_page.name_field).to_have_value(user_data["name"])
    expect(signup_page.email_field).to_have_value(user_data["email"])


@pytest.mark.regression
def test_signup_with_existing_email_shows_error(signup_page: SignUpPage, new_user: dict):
    # new_user already exists (created through the API in conftest.py)
    signup_page.new_user_signup("anyname", new_user["email"])
    expect(signup_page.email_exists_error).to_be_visible()
    expect(signup_page.page).to_have_url(lambda url: "/signup" in url)


@pytest.mark.regression
def test_signup_with_empty_name_is_blocked(signup_page: SignUpPage, user_data: dict):
    signup_page.new_user_signup("", user_data["email"])
    assert validation_message(signup_page.new_username) != ""
    expect(signup_page.account_info_heading).to_be_hidden()


@pytest.mark.regression
def test_signup_with_empty_email_is_blocked(signup_page: SignUpPage, user_data: dict):
    signup_page.new_user_signup(user_data["name"], "")
    assert validation_message(signup_page.new_email) != ""
    expect(signup_page.account_info_heading).to_be_hidden()


@pytest.mark.regression
@pytest.mark.parametrize("bad_email", ["plainmail", "no-user.com", "user@@domain.com", "@domain.com"])
def test_signup_with_invalid_email_format_is_blocked(signup_page: SignUpPage, user_data: dict, bad_email: str):
    # note: "missing@domain" is NOT here - browsers treat it as a valid email
    signup_page.new_user_signup(user_data["name"], bad_email)
    assert validation_message(signup_page.new_email) != ""
    expect(signup_page.account_info_heading).to_be_hidden()


@pytest.mark.regression
def test_signup_without_password_is_blocked(signup_page: SignUpPage, user_data: dict):
    signup_page.new_user_signup(user_data["name"], user_data["email"])
    expect(signup_page.account_info_heading).to_be_visible()
    signup_page.male_gender.click()
    signup_page.create_account.click()
    assert validation_message(signup_page.password_field) != ""
    expect(signup_page.account_created_heading).to_be_hidden()


@pytest.mark.regression
def test_signup_without_mandatory_address_fields_is_blocked(signup_page: SignUpPage, user_data: dict):
    signup_page.new_user_signup(user_data["name"], user_data["email"])
    signup_page.fill_account_information("male", user_data["password"], "7", "November", "2003")
    signup_page.create_account.click()
    assert validation_message(signup_page.address_first_name) != ""
    expect(signup_page.account_created_heading).to_be_hidden()


@pytest.mark.regression
def test_new_user_can_delete_account(signup_page: SignUpPage, user_data: dict):
    signup_page.register_new_account(user_data)
    signup_page.continue_button.click()
    signup_page.delete_account_link.click()
    expect(signup_page.account_deleted_heading).to_be_visible()
