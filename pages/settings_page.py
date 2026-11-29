from playwright.sync_api import Locator, Page

from pages.base_page import BasePage


class SettingsPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.logout_butt = page.get_by_role("button", name="Or click here to logout.")

    def open(self, path="/settings"):
        super().open(path)

    def user_locator(self, username) -> Locator:
        return self.page.get_by_role("link", name=username)

    def logout(self) -> None:
        self.click(self.logout_butt, "Выходим из аккаунта: ")
