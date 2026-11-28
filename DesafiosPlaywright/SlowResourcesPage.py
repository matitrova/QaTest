from playwright.sync_api import Locator, Page

from base_page import BasePage


class SlowResourcesPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.heading: Locator = page.get_by_role("heading", name="Slow Resources")
        self.description: Locator = page.locator(".example p")
