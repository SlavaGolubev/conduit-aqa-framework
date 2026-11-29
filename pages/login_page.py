from playwright.sync_api import Page

from pages.base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.email_field = self.page.get_by_placeholder("Email")
        self.password_field = self.page.get_by_placeholder("Password")
        self.submit_button = self.page.get_by_role("button", name="Sign in")

    def open(self, path: str = "/login"):
        super().open(path)

    def login(self, email: str, password: str):
        self.fill(self.email_field, email, step_name="Вводим email")
        self.fill(self.password_field, password, step_name="Вводим пароль")
        self.click(self.submit_button, step_name="Нажимаем на кнопку Sign in")
