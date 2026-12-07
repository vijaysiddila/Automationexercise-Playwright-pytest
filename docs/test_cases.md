# Test Cases

Application under test: https://automationexercise.com
Each row maps to an automated test. Run everything with `pytest`.

## Signup (`tests/ui/test_signup.py`)

| ID | Scenario | Expected result | Marker |
|----|----------|-----------------|--------|
| TC-SU-01 | Open Signup / Login page | Name, email and Signup button are visible | smoke |
| TC-SU-02 | Sign up with valid data | "Account Created!" shown, user is logged in after Continue | smoke |
| TC-SU-03 | Sign up choosing Mr / Mrs | Account is created for both genders | regression |
| TC-SU-04 | Reach Account Information page | Name and email are carried over to the form | regression |
| TC-SU-05 | Sign up with an email that already exists | "Email Address already exist!" is shown | regression |
| TC-SU-06 | Submit with empty name | Browser blocks the form | regression |
| TC-SU-07 | Submit with empty email | Browser blocks the form | regression |
| TC-SU-08 | Submit with invalid email formats (4 variants) | Browser blocks the form | regression |
| TC-SU-09 | Create account without password | Browser blocks the form | regression |
| TC-SU-10 | Create account without mandatory address fields | Browser blocks the form | regression |
| TC-SU-11 | Delete account after signup | "Account Deleted!" is shown | regression |

## Login (`tests/ui/test_login.py`)

| ID | Scenario | Expected result | Marker |
|----|----------|-----------------|--------|
| TC-LG-01 | Open login page | Email, password and Login button are visible | smoke |
| TC-LG-02 | Login with valid credentials | "Logged in as <name>" is shown | smoke |
| TC-LG-03 | Login with wrong password | "Your email or password is incorrect!" | regression |
| TC-LG-04 | Login with unregistered email | Same error message | regression |
| TC-LG-05 | Login with empty email | Browser blocks the form | regression |
| TC-LG-06 | Logout | User is back on the login page | regression |

## Products (`tests/ui/test_products.py`)

| ID | Scenario | Expected result | Marker |
|----|----------|-----------------|--------|
| TC-PR-01 | Open All Products page | Products and search box are visible | smoke |
| TC-PR-02 | Search "top", "dress", "jeans" | "Searched Products" and at least one matching name | smoke |
| TC-PR-03 | Search a word that does not exist | No products are shown | regression |
| TC-PR-04 | Open a product | Category, price, availability, condition and brand are shown | regression |
| TC-PR-05 | Compare product name in list and in details | Names are identical | regression |
| TC-PR-06 | Filter by category (Women > Tops) | Category page with products | regression |
| TC-PR-07 | Filter by brand (Polo, H&M, Biba) | Brand page with products | regression |
| TC-PR-08 | Compare UI search count with API search count | Same number of products | regression |

## Cart and Checkout (`tests/ui/test_cart.py`)

| ID | Scenario | Expected result | Marker |
|----|----------|-----------------|--------|
| TC-CT-01 | Add a product to the cart | Product name appears in the cart | smoke |
| TC-CT-02 | Add two products | Cart has two rows | regression |
| TC-CT-03 | Add a product with quantity 3 | Total = price x quantity | regression |
| TC-CT-04 | Remove a product | "Cart is empty" is shown | regression |
| TC-CT-05 | Guest clicks Proceed To Checkout | Pop-up asks to Register / Login | regression |
| TC-CT-06 | Logged-in user clicks Proceed To Checkout | Address Details and Review Your Order are shown | regression |
| TC-CT-07 | Logged-in user places an order | "Order Placed!" is shown | e2e |

## API (`tests/api/`)

| ID | Endpoint | Scenario | Expected responseCode | Marker |
|----|----------|----------|-----------------------|--------|
| TC-API-01 | GET /api/productsList | All products | 200 | smoke |
| TC-API-02 | GET /api/productsList | Every product has id, name, price, brand, category | 200 | regression |
| TC-API-03 | POST /api/productsList | Method not supported | 405 | regression |
| TC-API-04 | POST /api/productsList | Error uses a real HTTP status (documents BUG-001) | HTTP 405 | known_bug |
| TC-API-05 | POST /api/searchProduct | Search top / tshirt / jeans | 200 | smoke |
| TC-API-06 | POST /api/searchProduct | Missing search_product parameter | 400 | regression |
| TC-API-07 | POST /api/searchProduct | Unknown term gives empty list | 200 | regression |
| TC-API-08 | GET /api/brandsList | All brands | 200 | smoke |
| TC-API-09 | PUT /api/brandsList | Method not supported | 405 | regression |
| TC-API-10 | POST /api/createAccount | Create a user | 201 | smoke |
| TC-API-11 | POST /api/createAccount | Duplicate email | 400 | regression |
| TC-API-12 | POST /api/verifyLogin | Valid details | 200 | smoke |
| TC-API-13 | POST /api/verifyLogin | Wrong password | 404 | regression |
| TC-API-14 | POST /api/verifyLogin | Missing email | 400 | regression |
| TC-API-15 | DELETE /api/verifyLogin | Method not supported | 405 | regression |
| TC-API-16 | GET /api/getUserDetailByEmail | Returns the right user | 200 | regression |
| TC-API-17 | PUT /api/updateAccount | City is changed and can be read back | 200 | regression |
| TC-API-18 | DELETE /api/deleteAccount | Deleted account can no longer log in | 200, then 404 | regression |
