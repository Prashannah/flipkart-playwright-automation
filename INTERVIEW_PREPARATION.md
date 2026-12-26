# Flipkart Automation Framework Interview Guide

## 1. Project Introduction

This project is a Python Playwright + Pytest automation framework for publicly
accessible Flipkart homepage, search, product, cart, and login flows. It uses
Page Object Model, JSON test data, fixtures, logging, parametrization, markers,
and pytest-html reporting.

## 2. Why Playwright?

Playwright provides auto-waiting, reliable browser context isolation, modern
role and label locators, and Chromium/Firefox/WebKit support. Sync API is used
because the project is written in a straightforward synchronous style.

## 3. Why Python and Pytest?

Python is readable and widely used in QA. Pytest provides fixtures,
parametrization, markers, assertion reporting, plugins, and flexible test
selection.

## 4. Page Object Model

Each page class owns its locators and interactions. Tests remain responsible
for assertions. `BasePage` owns navigation and common Playwright interactions.

## 5. Browser Fixtures

The Playwright manager, browser, and contexts are fixtures in `conftest.py`.
Browser is session-scoped, while context and page are function-scoped. This
balances resource reuse and test isolation.

## 6. JSON-Driven Testing

Search terms, invalid terms, categories, product expectations, and login inputs
come from `test_data/test_data.json`. Tests load the JSON through fixtures or
module-level data and pass values into `pytest.mark.parametrize`.

## 7. Parametrization

Parametrization executes the same test logic independently for multiple inputs.
For example, one iPhone/laptop/headphones test method creates multiple cases.

## 8. Locator Selection

Prefer roles, labels, placeholders, and exact text. Use stable `href` patterns
only when they represent a real navigation contract. Avoid XPath and broad
positional CSS selectors.

## 9. Implicit and Explicit Waits

Implicit waits rely on global timeout behavior and are harder to diagnose.
Explicit waits use conditions such as visibility, DOM load, or URL matching.
Playwright locators also auto-wait for actionable states.

## 10. Assertions

Assertions are kept in tests. They verify titles, URL state, visibility,
retrieved product names/prices, and safe login validation rather than only
printing values.

## 11. Exceptions

The framework uses Playwright timeout exceptions and capability checks.
Unavailable login/cart functionality is skipped only when the interface cannot
be genuinely tested. This is preferable to fabricating success.

## 12. Logging

`utils/logger.py` creates timestamped log files and console output.
`conftest.py` logs test outcomes. `BasePage` logs navigation and interactions
without exposing credentials or sensitive values.

## 13. HTML Reports

`pytest-html` is the only reporting dependency. It generates a self-contained
HTML report with `--html=reports/report.html --self-contained-html`.

## 14. Debugging Failures

Run the failing test by node ID with `-v`, inspect Pytest output and logs,
verify live locators, then fix the source locator or assertion. Do not retry
until success with mocks or screenshots.

## 15. Identifying Flaky Tests

Repeatedly inspect timing, live data, network state, modal state, regional UI,
locator uniqueness, and shared browser state. Re-run isolated tests and compare
timestamps and logs. A fixed sleep is not a fix.

## 16. Challenges and Solutions

- Login UI changes and blocking: capability checks and legitimate skips.
- Cart mutation requires authentication: empty-cart validation and honest skip.
- Homepage logo regional variants: brand-specific or capability-gated locator.
- Invalid searches return fallback results: assert query state and result
  rendering instead of claiming zero results.
- Test isolation: fresh context and page fixtures.

## 17. Current Limitations

Cart mutation and login OTP flows are not bypassed or entered. Add to Cart may
not be available for a selected live product. UI and inventory can vary by
region and session.

## 18. Likely Interview Questions

1. **What is Playwright Sync API?** It runs browser commands synchronously.
2. **What is POM?** A design pattern separating locators/actions from tests.
3. **Why fixtures?** Reusable setup/cleanup and dependency injection.
4. **Difference between fixture scope and test scope?** Scope controls reuse.
5. **When should a fixture be session-scoped?** For expensive shared resources.
6. **Why function-scoped context/page?** To isolate cookies and state.
7. **What happens if a fixture yields and raises?** Cleanup code after `yield`
   still executes when structured with `try/finally`.
8. **What is auto-waiting?** Playwright waits for actionable conditions.
9. **What is an explicit wait?** A condition wait written in code.
10. **What is a fixed wait?** `sleep()`/timeout delay; generally avoided.
11. **How is the base URL managed?** Through the `base_url` fixture.
12. **How are locators kept maintainable?** They are properties inside page classes.
13. **What makes a locator stable?** Role/label/placeholder/text semantics.
14. **Why avoid XPath?** It is usually coupled to DOM structure.
15. **How is JSON used?** It supplies test inputs and expected product values.
16. **What does parametrization do?** Expands one test into multiple inputs.
17. **What is a marker?** A label for selecting or categorizing tests.
18. **What is smoke testing?** A fast critical-path subset.
19. **What is regression testing?** Re-running existing behavior after changes.
20. **How is HTML reporting generated?** The pytest-html plugin receives pytest results.
21. **Why is there no screenshot capture?** It is outside project requirements
    and must not replace assertions or browser evidence.
22. **How are skipped tests documented?** With a specific capability reason.
23. **What is the difference between skip and fail?** Skip means not applicable;
    fail means behavior or assertion did not pass.
24. **How does URL validation work?** Tests compare query and route state.
25. **How are product names retrieved?** Through result-card inner text.
26. **How are prices extracted?** Rupee text is matched from result or detail content.
27. **How are login fields validated safely?** Only empty/invalid inputs are used.
28. **Why not assert login success?** OTP/account access is protected and unavailable.
29. **How would cart mutation be implemented?** Only after observing a real cart
    control and using anonymous/safe test state.
30. **How would CI run this framework?** Install dependencies, Chromium, then pytest
    with HTML output and timeout-aware browser configuration.

## 19. Scenario-Based Questions

1. **Homepage loads with a regional modal:** Close only the visible close control,
   then continue; never assume the modal shape.
2. **Search card structure changes:** Prefer the `/p/` link and role behavior,
   then verify at least name/price text.
3. **Login modal is shown instead of a page:** The POM can observe the modal,
   but must not send real credentials or OTP.
4. **Cart is empty:** Assert the exact empty-cart state and do not attempt checkout.
5. **Product has no Add to Cart:** Capability-check and document the limitation
   rather than falsely reporting cart coverage.

## 20. Two-Minute Project Explanation

"I built a Python Playwright automation framework for Flipkart using Pytest and
Page Object Model. The project has separate page classes for homepage, search,
product, cart, and login, with `BasePage` for common navigation and waits.
Pytest fixtures manage Playwright, browser, context, and page lifecycle. JSON
contains valid and invalid search terms, categories, product expectations, and
invalid login inputs. Tests verify live URLs, titles, search results, product
details, login input behavior, cart navigation, and empty-cart state. Protected
actions are not bypassed. Login OTP and real purchases are outside scope.
Timestamped logs and pytest-html reporting are included. I also capability-check
the live UI because Flipkart changes by region and session. The final validation
is recorded in the HTML report instead of being fabricated."

## 21. Final Recorded Validation

The final complete headless run collected 25 cases and produced:

- 20 passed
- 7 skipped
- 0 failed

Smoke validation produced 7 passed, 2 skipped, and 0 failed. The
regression suite produced 8 passed and 0 failed. Headed mode collected
all 27 tests and the cart navigation test passed in headed execution.
