# Automation Exercise - UI and API Test Automation

End-to-end test automation framework for the practice e-commerce site
[automationexercise.com](https://automationexercise.com), built with **Python, Playwright and Pytest**.
It covers Signup, Login, Products, Cart, Checkout and the site's public REST API.

## What this project shows
- Page Object Model with a small base class
- UI tests and API tests in one framework (`playwright.request` for API calls)
- API used for fast test setup and cleanup (every test creates its own user and deletes it afterwards)
- Parametrized tests and `smoke` / `regression` / `api` / `e2e` / `known_bug` markers
- Self-contained HTML report with a **screenshot embedded for every failed UI test**
- Video and Playwright trace saved when a test fails
- Documented test cases and a bug-reporting process
- GitHub Actions pipeline that runs smoke and API tests on every push

## Tech stack
Python 3.10+ | Playwright | Pytest | pytest-html | GitHub Actions

## Project structure
```
automationexercise-playwright-pytest/
├── conftest.py              # API client, user fixtures, HTML report hooks
├── pytest.ini               # base_url, markers, report and evidence options
├── requirements.txt
├── pages/                   # Page Objects
│   ├── base_page.py
│   ├── login_page.py
│   ├── signup_page.py
│   ├── products_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── ui/                  # browser tests (+ ui/conftest.py with UI fixtures)
│   │   ├── test_signup.py
│   │   ├── test_login.py
│   │   ├── test_products.py
│   │   └── test_cart.py
│   └── api/                 # API tests (no browser is opened)
│       ├── test_products_api.py
│       ├── test_brands_api.py
│       └── test_user_api.py
├── utils/helpers.py         # test data and small helpers
├── docs/
│   ├── test_cases.md        # all test cases in table form
│   ├── BUG_LOG.md           # bug summary table + how bugs are handled
│   └── bug_reports/         # detailed bug reports and a template
├── reports/                 # generated HTML report and failure evidence
└── .github/workflows/tests.yml
```

## Setup
```bash
git clone https://github.com/<your-username>/automationexercise-playwright-pytest.git
cd automationexercise-playwright-pytest

python -m venv .venv
# Windows:  .venv\Scripts\activate
# Mac/Linux: source .venv/bin/activate

pip install -r requirements.txt
playwright install chromium
```

## Run the tests
```bash
pytest                          # everything
pytest -m smoke                 # quick checks only
pytest -m api                   # API tests only
pytest -m "not api"             # UI tests only
pytest tests/ui/test_login.py   # one file
pytest --headed                 # watch the browser
pytest -n 2                     # parallel (needs: pip install pytest-xdist)
```

## Reports
After a run, open `reports/report.html` in any browser.
- Failed UI tests show a full-page screenshot inside the report.
- Screenshots, videos and traces of failed tests are saved in `reports/evidence/`.
- Open a trace with `playwright show-trace reports/evidence/<test-folder>/trace.zip`.

## Test cases and bugs
- All test cases: [docs/test_cases.md](docs/test_cases.md)
- Bug summary: [docs/BUG_LOG.md](docs/BUG_LOG.md)
- Bug report template: [docs/bug_reports/BUG_TEMPLATE.md](docs/bug_reports/BUG_TEMPLATE.md)

## Design decisions
- **One user per test.** `user_data` / `new_user` fixtures generate unique data and delete the account in teardown, so tests never depend on each other.
- **API for setup, UI for the real check.** Creating a user through the API is much faster than clicking through the signup form.
- **The site always answers HTTP 200.** The real result is in `body["responseCode"]`, so API tests assert on that (see `utils/helpers.py` and BUG-001).
- **Ads are blocked** in UI tests because Google ads can cover buttons and make tests flaky.

## Known limitations
- The site is a public practice site and can be slow or show ads, so a UI test may occasionally fail for reasons outside the code.
- Locators depend on the site's current HTML.

## Author
Vijay - QA automation fresher | Playwright with Python
