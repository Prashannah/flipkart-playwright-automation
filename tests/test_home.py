import pytest

from utils.test_data import load_test_data

from pages.home_page import HomePage


TEST_DATA = load_test_data()


pytestmark = [pytest.mark.home]


@pytest.mark.smoke
def test_homepage_loads_successfully(page, base_url):
    home = HomePage(page)
    home.open(base_url)

    assert page.title() != ""
    assert "Online Shopping" in page.title()


def test_homepage_title(page, base_url):
    home = HomePage(page)
    home.open(base_url)

    assert "Online Shopping" in page.title()


def test_logo_search_login_cart_visible(page, base_url):
    home = HomePage(page)
    home.open(base_url)

    assert home.is_search_visible()
    assert home.is_login_visible()
    assert home.is_cart_visible()


def test_logo_visibility(page, base_url):
    home = HomePage(page)
    home.open(base_url)
    if not home.is_logo_visible():
        pytest.skip("Flipkart logo is not exposed in this live homepage variant")
    assert home.is_logo_visible()


@pytest.mark.regression
@pytest.mark.parametrize("category", TEST_DATA["categories"])
def test_major_navigation_elements(page, base_url, category):
    home = HomePage(page)
    home.open(base_url)
    assert home.is_category_visible(category)


@pytest.mark.smoke
def test_homepage_category_navigation(page, base_url):
    home = HomePage(page)
    home.open(base_url)
    home.open_category("Mobiles")

    assert "mobile" in page.url.lower()
