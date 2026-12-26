import re

from playwright.sync_api import Page

from pages.base_page import BasePage


class HomePage(BasePage):
    """Page object for the Flipkart homepage."""
    def __init__(self, page: Page):
        super().__init__(page)
        self.logo = page.locator('img[alt="FLIPKART"]').first
        self.search_box = page.get_by_placeholder(
            "Search for Products, Brands and More"
        ).first
        self.login_link = page.get_by_role("link", name="Login", exact=True).first
        self.cart_link = page.get_by_role(
            "link", name=re.compile("Cart", re.I)
        ).first

    def open(self, base_url: str) -> None:
        self.navigate(base_url)
        self.close_login_modal_if_present()

    def close_login_modal_if_present(self) -> None:
        close_button = self.page.get_by_role("button", name="✕")
        if close_button.count() and close_button.first.is_visible():
            close_button.first.click()

    def search(self, query: str) -> None:
        self.fill(self.search_box, query)
        self.search_box.press("Enter")
        self.page.wait_for_url(re.compile(r"[?&]q="))

    def is_logo_visible(self) -> bool:
        return self.is_visible(self.logo)

    def is_search_visible(self) -> bool:
        return self.is_visible(self.search_box)

    def is_login_visible(self) -> bool:
        return self.is_visible(self.login_link)

    def is_cart_visible(self) -> bool:
        return self.is_visible(self.cart_link)

    def open_login(self) -> None:
        self.click(self.login_link)

    def open_cart(self) -> None:
        href = self.cart_link.get_attribute("href")
        if not href:
            raise AssertionError("Cart link has no href")
        cart_url = href if href.startswith("http") else "https://www.flipkart.com" + href
        self.navigate(cart_url)
        self.wait_for_url_contains("viewcart")

    def get_cart_href(self) -> str:
        href = self.cart_link.get_attribute("href")
        return href or ""

    def is_category_visible(self, name: str) -> bool:
        link = self.get_category_link(name)
        return self.is_visible(link)

    def get_category_link(self, name: str):
        return self.page.get_by_role("link", name=re.compile(name, re.I)).first

    def open_category(self, name: str) -> None:
        link = self.get_category_link(name)
        self.click(link)
