import pytest

from pages.home_page import HomePage
from pages.search_page import SearchPage
from utils.test_data import load_test_data


pytestmark = [pytest.mark.search]

TEST_DATA = load_test_data()

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.parametrize("query", TEST_DATA["valid_products"])
def test_search_valid_product(page, base_url, query):
    home = HomePage(page)
    home.open(base_url)
    home.search(query)

    search = SearchPage(page)
    assert "search?q=" in page.url
    assert len(search.get_visible_result_cards()) > 0
    assert search.has_relevant_results(query)


@pytest.mark.parametrize("query", TEST_DATA["valid_products"][1:])
def test_search_different_categories(page, base_url, query):
    home = HomePage(page)
    home.open(base_url)
    home.search(query)

    search = SearchPage(page)
    assert len(search.get_visible_result_cards()) > 0


def test_search_product_names_and_prices_visible(page, base_url, test_data):
    home = HomePage(page)
    home.open(base_url)
    home.search(test_data["valid_products"][0])

    search = SearchPage(page)
    names = search.get_result_names()
    prices = search.get_result_prices()
    assert names
    assert prices


@pytest.mark.parametrize("query", TEST_DATA["invalid_products"])
def test_invalid_product_search(page, base_url, query):
    home = HomePage(page)
    home.open(base_url)
    home.search(query)

    search = SearchPage(page)
    assert f"q={query}" in page.url
    assert search.search_box.input_value() == query
    assert len(search.get_visible_result_cards()) > 0


def test_empty_search_input(page, base_url, test_data):
    home = HomePage(page)
    home.open(base_url)
    home.fill(home.search_box, test_data["empty_search"])
    home.search_box.press("Enter")

    search = SearchPage(page)
    assert "search?q=" in page.url
    assert search.search_box.input_value() == ""
