import allure
import pytest
from playwright.sync_api import Page

from conduit_api.conduit_api import ConduitAPI
from models.api_models import RegistrationResponse
from utils.config import settings
from utils.data_generator import generate_user


@pytest.fixture(scope="session")
def base_url():
    return settings.base_url


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {**browser_context_args, "viewport": {"width": 1920, "height": 1080}}


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    return {
        **browser_type_launch_args,
        "headless": settings.headless,
    }


@pytest.fixture(scope="function")
def page(page: Page):
    page.set_default_timeout(settings.timeout)
    return page


@pytest.fixture(scope="function")
def logined_client():
    user = generate_user()
    client = ConduitAPI()
    response = client.register_user(
        email=user.email, username=user.username, password=user.password
    )
    assert response.status_code == 201
    token = response.json()["user"]["token"]
    return client, token


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        page = item.funcargs.get("page")
        if page:
            try:
                allure.attach(
                    body=page.screenshot(full_page=True),
                    name="screenshot_on_failure",
                    attachment_type=allure.attachment_type.PNG,
                )
            except Exception as e:
                print(f"Failed to take screenshot: {e}")


@pytest.fixture
def conduit_client():
    conduit_api = ConduitAPI()
    yield conduit_api
    conduit_api.client.close()


@pytest.fixture
def authorized_user(conduit_client):
    gen_user = generate_user()
    response = conduit_client.register_user(
        email=gen_user.email, username=gen_user.username, password=gen_user.password
    )
    user = RegistrationResponse(**response.json())
    return user
