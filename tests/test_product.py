import pytest

from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.search_page import SearchPage


pytestmark = [pytest.mark.product]


@pytest.mark.smoke
def test_open_product_from_search(page, base_url, test_data):
    home = HomePage(page)
    home.open(base_url)
    home.search(test_data["valid_products"][0])

    search = SearchPage(page)
    search.open_first_result()

    product = ProductPage(page)
    assert "/p/" in page.url
    assert test_data["product"]["title"] in product.get_title()


@pytest.mark.regression
def test_product_title_and_price(page, base_url, test_data):
    home = HomePage(page)
    home.open(base_url)
    home.search(test_data["valid_products"][0])

    search = SearchPage(page)
    search.open_first_result()

    product = ProductPage(page)
    assert test_data["product"]["title"] in product.get_title()
    assert product.get_price().startswith("₹")


def test_product_image_and_highlights(page, base_url, test_data):
    home = HomePage(page)
    home.open(base_url)
    home.search(test_data["valid_products"][0])

    search = SearchPage(page)
    search.open_first_result()

    product = ProductPage(page)
    assert product.is_image_visible()
    assert product.get_highlights() != ""
