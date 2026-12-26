import re

from playwright.sync_api import Page

from pages.base_page import BasePage


class LoginPage(BasePage):
    """Page object for Flipkart's safe login-interface validations."""
    def __init__(self, page: Page):
        super().__init__(page)
        self.entry_link = page.get_by_role(
            "link", name="Login", exact=True
        ).first
        self.heading = page.get_by_text(
            "Log in for the best experience", exact=True
        ).first
        self.phone_input = page.get_by_role(
            "textbox", name="Phone Number", exact=True
        )
        self.email_option = page.get_by_text("Use Email-ID")
        self.continue_button = page.get_by_role("button", name="Continue")
        self.terms_link = page.get_by_role("link", name="Terms of Use")
        self.privacy_link = page.get_by_role("link", name="Privacy Policy")

    def open(self, base_url: str) -> None:
        self.navigate(base_url)
        close_button = self.page.get_by_role("button", name="✕")
        if close_button.count() and close_button.first.is_visible():
            close_button.first.click()

        login_link = self.page.get_by_role("link", name="Login", exact=True).first
        if login_link.count() and login_link.is_visible():
            login_link.click()
        else:
            self.navigate(base_url + "login?ret=/")

    def is_interface_visible(self) -> bool:
        return (
            self.phone_input.count() > 0
            and self.phone_input.is_visible()
            and self.continue_button.count() > 0
            and self.continue_button.is_visible()
            and self.heading.count() > 0
            and self.heading.is_visible()
        )

    def is_continue_disabled(self) -> bool:
        return self.continue_button.is_disabled()

    def fill_phone(self, value: str) -> None:
        self.fill(self.phone_input, value)
