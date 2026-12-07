# Bug Log

Every bug found by this suite is listed here, with a detailed report in `docs/bug_reports/`.

## How a bug is handled in this project
1. A test fails. Check the screenshot, video and trace in `reports/evidence/`.
2. Decide: is it a mistake in my test, or a real bug in the website?
3. If it is a real bug, write a report from `docs/bug_reports/BUG_TEMPLATE.md`.
4. Mark the test with `@pytest.mark.known_bug` and `@pytest.mark.xfail(reason="BUG-xxx ...")`
   so the suite stays green and the test starts to fail loudly when the site is fixed.
5. Add a row to the table below.

## Bugs

| ID | Module | Title | Severity | Status | Report |
|----|--------|-------|----------|--------|--------|
| BUG-001 | API | API errors are returned with HTTP 200 instead of a real error status | Low | To be confirmed on first run | [BUG-001](bug_reports/BUG-001_api_http_status_always_200.md) |

<!-- Add the real bugs you find after running the suite. Do not list a bug you have not reproduced. -->


