import re

from playwright.sync_api import Page

from pages.base_page import BasePage


class CartPage(BasePage):
    """Page object for Flipkart cart navigation and supported cart states."""
    def __init__(self, page: Page):
        super().__init__(page)
        self.empty_cart_heading = page.get_by_text(
            "Missing Cart items?", exact=True
        )
        self.remove_buttons = page.get_by_role(
            "button", name=re.compile(r"(Remove|Delete)", re.I)
        )
        self.quantity_controls = page.locator(
            'button[name="plus"], button[name="minus"], input[type="text"]'
        )

    def open(self, base_url: str = "https://www.flipkart.com/") -> None:
        cart_url = base_url.rstrip("/") + "/viewcart?marketplace=FLIPKART"
        self.navigate(cart_url)
        self.page.wait_for_url(re.compile(r"/viewcart(?:\?|$)", re.I))

    def has_empty_cart_message(self) -> bool:
        return self.empty_cart_heading.count() > 0 and self.empty_cart_heading.first.is_visible()

    def get_empty_cart_message(self) -> str:
        if not self.has_empty_cart_message():
            return ""
        return self.text(self.empty_cart_heading.first)

    def remove_first_item_if_available(self) -> bool:
        if self.remove_buttons.count() == 0:
            return False
        self.click(self.remove_buttons.first)
        confirm = self.page.get_by_role(
            "button", name=re.compile("Remove", re.I)
        ).last
        if confirm.count() and confirm.is_visible():
            confirm.click()
        return True

    def has_quantity_controls(self) -> bool:
        return self.quantity_controls.count() > 0
