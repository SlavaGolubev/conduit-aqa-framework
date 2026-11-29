from playwright.sync_api import Page

from pages.base_page import BasePage


class RegisterPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.username_field = page.get_by_placeholder("Username")
        self.email_field = page.get_by_placeholder("Email")
        self.password_field = page.get_by_placeholder("Password")
        self.submit_button = page.get_by_role("button", name="Sign up")

    def open(self, path: str = "/register"):
        super().open(path)

    def register(self, user_name: str, user_password: str, user_email: str):
        self.fill(self.username_field, user_name, "Вводим имя пользователя")
        self.fill(self.email_field, user_email, "Вводим email")
        self.fill(self.password_field, user_password, "Вводим пароль")
        self.click(self.submit_button, step_name="Нажимаем на кнопку Sign up")
