import allure
from playwright.sync_api import Locator, Page


class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.error_messages = page.locator(".error-messages")

    def open(self, path: str = "/"):
        with allure.step(f"Открываем страницу {path}"):
            self.page.goto(path, wait_until="domcontentloaded")

    def click(self, locator: Locator, step_name: str):
        with allure.step(f"{step_name}"):
            locator.click(timeout=10000)

    def fill(self, locator: Locator, value: str, step_name: str):
        with allure.step(f"{step_name}"):
            locator.fill(value)

    def get_text(self, locator: Locator) -> str:
        return locator.inner_text()

    def is_visible(self, locator: Locator) -> bool:
        return locator.is_visible()

    def get_error_messages(self) -> list[str]:
        errors = self.error_messages.locator("li")
        errors.first.wait_for(state="visible", timeout=5000)
        return [text.strip() for text in errors.all_inner_texts() if text.strip()]
