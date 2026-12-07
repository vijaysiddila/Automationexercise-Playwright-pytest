"""
Root conftest.py - fixtures used by BOTH ui and api tests.

api_context   -> API client (session scoped) used for fast setup / cleanup
user_data     -> a fresh unique user dict; the account is deleted after the test
new_user      -> same dict, but the account is already CREATED through the API

Also in this file:
- pytest_runtest_makereport : puts a screenshot inside the HTML report when a UI test fails
- pytest_html_report_title  : sets the title of the HTML report
"""
import pytest
from playwright.sync_api import Playwright

from utils.helpers import build_user, parse_response


# ---------------------------------------------------------------- API client
@pytest.fixture(scope="session")
def api_context(playwright: Playwright, base_url: str):
    context = playwright.request.new_context(base_url=base_url)
    yield context
    context.dispose()


# ---------------------------------------------------------------- users
@pytest.fixture
def user_data(api_context):
    """Unique user data. Whatever happens, the account is removed afterwards."""
    user = build_user()
    yield user
    api_context.delete(
        "/api/deleteAccount",
        form={"email": user["email"], "password": user["password"]},
    )


@pytest.fixture
def new_user(api_context, user_data: dict) -> dict:
    """Account already created through the API (fast, no UI needed)."""
    response = api_context.post("/api/createAccount", form=user_data)
    body = parse_response(response)
    assert body.get("responseCode") == 201, f"Account not created: {body}"
    return user_data


# ---------------------------------------------------------------- HTML report
@pytest.hookimpl(optionalhook=True)
def pytest_html_report_title(report):
    report.title = "Automation Exercise - Playwright + Pytest Test Report"


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """When a UI test fails, embed a full-page screenshot in the HTML report."""
    outcome = yield
    report = outcome.get_result()

    if report.when != "call" or not report.failed:
        return

    page = item.funcargs.get("page")  # API tests have no 'page'
    if page is None:
        return

    try:
        import base64

        from pytest_html import extras

        screenshot = base64.b64encode(page.screenshot(full_page=True)).decode()
        existing = getattr(report, "extras", [])
        report.extras = existing + [extras.png(screenshot, name="Failure screenshot")]
    except Exception:
        pass  # a missing screenshot must never hide the real test failure
