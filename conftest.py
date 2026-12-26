import logging
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright

from utils.logger import configure_logging
from utils.test_data import load_test_data


BASE_DIR = Path(__file__).resolve().parent


def pytest_configure(config):
    configure_logging(BASE_DIR / "logs")
    logger = logging.getLogger("flipkart")
    logger.info("Pytest session configured")


def pytest_runtest_logreport(report):
    if report.when != "call":
        return
    logger = logging.getLogger("flipkart")
    logger.info(
        "Test %s: %s",
        report.nodeid,
        report.outcome.upper(),
    )


@pytest.fixture(scope="session")
def base_url():
    return "https://www.flipkart.com/"


@pytest.fixture(scope="session")
def test_data():
    return load_test_data(BASE_DIR)


@pytest.fixture(scope="session")
def playwright():
    with sync_playwright() as playwright:
        yield playwright


@pytest.fixture(scope="session")
def browser(playwright, request):
    headed = request.config.getoption("--headed")
    browser = playwright.chromium.launch(headless=not headed)
    try:
        yield browser
    finally:
        browser.close()


@pytest.fixture
def context(browser):
    context = browser.new_context(
        viewport={"width": 1440, "height": 900},
        locale="en-IN",
        timezone_id="Asia/Kolkata",
    )
    context.set_default_timeout(15_000)
    context.set_default_navigation_timeout(30_000)
    try:
        yield context
    finally:
        context.close()


@pytest.fixture
def page(context):
    page = context.new_page()
    try:
        yield page
    finally:
        page.close()


def pytest_addoption(parser):
    mode = parser.getgroup("browser mode")
    mode.addoption(
        "--headless",
        action="store_true",
        default=True,
        help="Run Chromium in headless mode (default)",
    )
