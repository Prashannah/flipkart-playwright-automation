import pytest

from pages.cart_page import CartPage
from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.search_page import SearchPage


pytestmark = [pytest.mark.cart]


@pytest.mark.regression
def test_open_empty_or_existing_cart(page, base_url):
    home = HomePage(page)
    home.open(base_url)
    assert "/viewcart" in home.get_cart_href()
    home.open_cart()
    assert "/viewcart" in page.url
    cart = CartPage(page)
    if cart.has_empty_cart_message():
        assert cart.get_empty_cart_message() == "Missing Cart items?"


@pytest.mark.smoke
def test_cart_action_is_available_or_documented_as_blocked(
    page, base_url, test_data
):
    home = HomePage(page)
    home.open(base_url)
    home.search(test_data["valid_products"][0])

    search = SearchPage(page)
    search.open_first_result()
    product = ProductPage(page)

    if not product.is_add_to_cart_visible():
        pytest.skip(
            "Add to Cart is not exposed for the inspected product/session; "
            "Flipkart requires login or regional capability."
        )

    assert product.add_to_cart_if_available()
