from playwright.sync_api import Page

from pages.base_page import BasePage


class ArticlePage(BasePage):
    def __init__(self, page: Page, slug: str):
        super().__init__(page)
        self.slug = slug
        self.title_locator = page.locator("h1")

    def open(self, path: str = "/article"):
        super().open(f"{path}/{self.slug}")
