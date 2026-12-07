# BUG-001: API errors are returned with HTTP 200 instead of a real error status

| Field | Value |
|-------|-------|
| Bug ID | BUG-001 |
| Module | API |
| Severity | Low |
| Priority | Medium |
| Status | To be confirmed on first run of the suite |
| Environment | Playwright APIRequestContext, https://automationexercise.com |
| Found by test | `tests/api/test_products_api.py::test_error_response_uses_real_http_status_code` |

## Steps to reproduce
1. Send `POST https://automationexercise.com/api/productsList` (this endpoint only supports GET).
2. Look at the HTTP status of the response and at the JSON body.

## Expected result
HTTP status `405 Method Not Allowed`.

## Actual result
While building the suite I saw that the API answers with HTTP `200` and puts the real result
inside the JSON body (`"responseCode": 405`). Clients that only check the HTTP status
(monitoring, retry logic, API gateways) think the call succeeded.

## Evidence
Run `pytest tests/api/test_products_api.py -k real_http_status -rx` and read the xfail reason.
Before you publish this report, run that test and confirm the actual status for this endpoint.
If the status is already 405, delete this bug and the xfail test.

## Notes
All API tests use `utils.helpers.parse_response()` and assert on `body["responseCode"]` because of this behaviour.
