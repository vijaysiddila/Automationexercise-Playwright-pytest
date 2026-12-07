from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class SignUpPage(BasePage):
    URL = "/login"  # signup and login live on the same page

    def __init__(self, page: Page):
        super().__init__(page)
        # Step 1 - name + email
        self.signup_heading = page.get_by_text("New User Signup!")
        self.new_username = page.locator("[data-qa='signup-name']")
        self.new_email = page.locator("[data-qa='signup-email']")
        self.sign_up_button = page.locator("[data-qa='signup-button']")
        self.email_exists_error = page.get_by_text("Email Address already exist!")
        # Step 2 - account information
        self.account_info_heading = page.get_by_text("Enter Account Information")
        self.male_gender = page.locator("#id_gender1")
        self.female_gender = page.locator("#id_gender2")
        self.name_field = page.locator("#name")
        self.email_field = page.locator("#email")
        self.password_field = page.locator("#password")
        self.select_day = page.locator("#days")
        self.select_month = page.locator("#months")
        self.select_year = page.locator("#years")
        self.newsletter = page.locator("#newsletter")
        # Step 3 - address information
        self.address_first_name = page.locator("#first_name")
        self.address_last_name = page.locator("#last_name")
        self.address_company = page.locator("#company")
        self.address_1 = page.locator("#address1")
        self.address_2 = page.locator("#address2")
        self.select_country = page.locator("#country")
        self.state = page.locator("#state")
        self.city = page.locator("#city")
        self.pincode = page.locator("#zipcode")
        self.mobile_number = page.locator("[data-qa='mobile_number']")
        self.create_account = page.locator("[data-qa='create-account']")
        # After account creation
        self.account_created_heading = page.get_by_text("Account Created!")
        self.continue_button = page.locator("[data-qa='continue-button']")
        self.delete_account_link = page.locator("a[href='/delete_account']")
        self.account_deleted_heading = page.get_by_text("Account Deleted!")

    def open(self):
        super().open(self.URL)

    # ---------------------------------------------------------- steps
    def new_user_signup(self, name: str, email: str):
        self.new_username.fill(name)
        self.new_email.fill(email)
        self.sign_up_button.click()

    def fill_account_information(self, gender, password, day, month, year):
        if gender.lower() == "male":
            self.male_gender.click()
        elif gender.lower() == "female":
            self.female_gender.click()
        else:
            raise ValueError(f"unexpected gender: {gender}")
        self.password_field.fill(password)
        # the site's day option values are 1..31 (no leading zero)
        self.select_day.select_option(value=str(int(day)))
        self.select_month.select_option(label=month)
        self.select_year.select_option(value=str(year))
        self.newsletter.check()

    def fill_address_information(self, user: dict):
        self.address_first_name.fill(user["firstname"])
        self.address_last_name.fill(user["lastname"])
        self.address_company.fill(user["company"])
        self.address_1.fill(user["address1"])
        self.address_2.fill(user["address2"])
        self.select_country.select_option(label=user["country"])
        self.state.fill(user["state"])
        self.city.fill(user["city"])
        self.pincode.fill(user["zipcode"])
        self.mobile_number.fill(user["mobile_number"])

    def register_new_account(self, user: dict, gender: str = "male"):
        """Full signup flow, finishing with a click on 'Create Account'."""
        self.new_user_signup(user["name"], user["email"])
        expect(self.account_info_heading).to_be_visible()
        self.fill_account_information(
            gender,
            user["password"],
            user["birth_date"],
            user["birth_month"],
            user["birth_year"],
        )
        self.fill_address_information(user)
        self.create_account.click()
