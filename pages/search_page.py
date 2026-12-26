import re
from urllib.parse import urljoin

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage


class SearchPage(BasePage):
    """Page object for Flipkart search and result pages."""
    def __init__(self, page: Page):
        super().__init__(page)
        self.search_box = page.get_by_placeholder(
            "Search for Products, Brands and More"
        ).first
        self.result_cards = page.locator('a[href*="/p/"]')

    def search(self, query: str) -> None:
        self.fill(self.search_box, query)
        self.search_box.press("Enter")
        self.page.wait_for_url(re.compile(r"[?&]q=", re.I))
        self.wait_for_results()

    def wait_for_results(self) -> None:
        self.result_cards.first.wait_for(state="visible")

    def get_visible_result_cards(self) -> list[Locator]:
        cards = []
        for index in range(self.result_cards.count()):
            card = self.result_cards.nth(index)
            if card.is_visible():
                cards.append(card)
        return cards

    def get_result_names(self) -> list[str]:
        names = []
        for card in self.get_visible_result_cards():
            text = card.inner_text().strip()
            if text:
                names.append(text)
        return names

    def get_result_prices(self) -> list[str]:
        prices = []
        for card in self.get_visible_result_cards():
            text = card.inner_text()
            matches = re.findall(r"₹[\d,]+", text)
            if matches:
                prices.append(matches[-1])
        return prices

    def has_relevant_results(self, query: str) -> bool:
        query_terms = [term for term in re.split(r"\s+", query.lower()) if term]
        for card in self.get_visible_result_cards():
            card_text = card.inner_text().lower()
            if any(term in card_text for term in query_terms):
                return True
        return False

    def open_first_result(self) -> None:
        cards = self.get_visible_result_cards()
        if not cards:
            raise AssertionError("No visible product links found")
        href = cards[0].get_attribute("href")
        if not href:
            raise AssertionError("First product link has no href")
        href = urljoin(self.page.url, href)
        self.page.goto(href, wait_until="domcontentloaded")
        self.page.wait_for_load_state("domcontentloaded")
