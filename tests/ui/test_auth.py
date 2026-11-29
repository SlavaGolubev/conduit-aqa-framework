import pytest
from playwright.sync_api import Page, expect

from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from pages.settings_page import SettingsPage
from utils.data_generator import generate_user


@pytest.mark.ui
def test_registration_positive(page: Page):
    user = generate_user()
    register_page = RegisterPage(page)
    register_page.open()
    register_page.register(user.username, user.password, user.email)
    settings_page = SettingsPage(page)
    expect(settings_page.user_locator(user.username)).to_be_visible()


@pytest.mark.ui
@pytest.mark.parametrize(
    "credential, err_message",
    [("username", "username has already been taken"), ("email", "email has already been taken")],
    ids=["used_username", "used_email"],
)
def test_registration_negative(page: Page, credential: str, err_message: str):
    user1 = generate_user()
    register_page = RegisterPage(page)
    register_page.open()
    register_page.register(user1.username, user1.password, user1.email)
    settings_page = SettingsPage(page)
    expect(settings_page.user_locator(user1.username)).to_be_visible()
    settings_page.open()
    settings_page.logout()
    user2 = generate_user()
    setattr(user2, credential, getattr(user1, credential))
    register_page = RegisterPage(page)
    register_page.open()
    register_page.register(user2.username, user2.password, user2.email)
    assert err_message in register_page.get_error_messages()


@pytest.mark.ui
def test_login(page: Page):
    user = generate_user()
    register_page = RegisterPage(page)
    register_page.open()
    register_page.register(user.username, user.password, user.email)
    settings_page = SettingsPage(page)
    expect(settings_page.user_locator(user.username)).to_be_visible()
    settings_page.open()
    settings_page.logout()
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(user.email, user.password)
    settings_page = SettingsPage(page)
    expect(settings_page.user_locator(user.username)).to_be_visible()


@pytest.mark.ui
def test_login_negative(page: Page):
    user = generate_user()
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(user.email, user.password)
    assert "email or password is invalid" in login_page.get_error_messages()
