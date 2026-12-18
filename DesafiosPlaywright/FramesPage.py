from base_page import BasePage
from playwright.sync_api import Locator, Page


class FramesPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.titulo: Locator = page.locator("#content h3")
        self.link_nested_frames: Locator = page.locator("#content a[href='/nested_frames']")
        self.link_iframe: Locator = page.locator("#content a[href='/iframe']")
