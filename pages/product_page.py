import re

from playwright.sync_api import Page

from pages.base_page import BasePage


class ProductPage(BasePage):
    """Page object for live Flipkart product-detail pages."""
    def __init__(self, page: Page):
        super().__init__(page)
        self.title = page.locator("h1").first
        self.price = page.get_by_text(re.compile(r"^₹[\d,]+$")).first
        self.product_images = page.locator(
            'img[src*="/mobile/"], img[src*="xif0q/mobile"]'
        )
        self.highlights = page.get_by_text(
            re.compile(r"(GB ROM|Processor|Rear Camera|Front Camera|Display)", re.I)
        )
        self.add_to_cart = page.get_by_role(
            "button", name=re.compile("Add to Cart", re.I)
        ).first

    def get_title(self) -> str:
        return self.text(self.title)

    def get_price(self) -> str:
        return self.text(self.price)

    def is_image_visible(self) -> bool:
        return self.product_images.count() > 0 and self.product_images.first.is_visible()

    def is_add_to_cart_visible(self) -> bool:
        return self.add_to_cart.count() > 0 and self.add_to_cart.is_visible()

    def add_to_cart_if_available(self) -> bool:
        if not self.is_add_to_cart_visible():
            return False
        self.click(self.add_to_cart)
        return True

    def get_highlights(self) -> str:
        if self.highlights.count():
            return self.highlights.first.inner_text().strip()
        return ""
