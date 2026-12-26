import re
import logging
from typing import Pattern

from playwright.sync_api import Locator, Page


class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.logger = logging.getLogger("flipkart")

    def navigate(self, url: str) -> None:
        self.logger.info("Navigating to %s", url)
        self.page.goto(url, wait_until="domcontentloaded")

    def click(self, locator: Locator) -> None:
        self.wait_for_visible(locator)
        locator.click()
        self.logger.info("Clicked locator: %s", locator)

    def fill(self, locator: Locator, text: str) -> None:
        self.wait_for_visible(locator)
        locator.fill(text)
        self.logger.info("Filled visible text field")

    def text(self, locator: Locator) -> str:
        self.wait_for_visible(locator)
        value = locator.inner_text().strip()
        self.logger.info("Retrieved text: %s", value[:100])
        return value

    def is_visible(self, locator: Locator) -> bool:
        return locator.count() > 0 and locator.first.is_visible()

    def wait_for_visible(self, locator: Locator, timeout: int | None = None) -> None:
        if timeout is not None:
            locator.wait_for(state="visible", timeout=timeout)
        else:
            locator.wait_for(state="visible")

    def wait_for_loaded(self) -> None:
        self.page.wait_for_load_state("domcontentloaded")

    def wait_for_url_contains(self, text: str) -> None:
        self.page.wait_for_url(re.compile(re.escape(text)))

    def get_title(self) -> str:
        return self.page.title()

    def get_current_url(self) -> str:
        return self.page.url

    def role_name(self, role: str, name: str | Pattern[str]) -> Locator:
        return self.page.get_by_role(role, name=name)
