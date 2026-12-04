import allure
from httpx import Client, Response

from utils.config import settings


class ConduitAPI:
    USERS_ENDPOINT = "/users"
    CURRENTUSER_ENDPOINT = "/user"
    LOGIN_ENDPOINT = "/users/login"
    TAGS_ENDPOINT = "/tags"
    ARTICLE_ENDPOINT = "/articles"

    def __init__(self):
        self.client = Client(base_url=settings.api_url, timeout=settings.timeout / 1000)

    def register_user(self, email: str, username: str, password: str) -> Response:
        body = {"user": {"username": username, "email": email, "password": password}}
        with allure.step(
            f"POST запрос на {self.USERS_ENDPOINT} с username, email и password пользователя."
        ):
            response = self.client.post(self.USERS_ENDPOINT, json=body)
        if response.status_code == 201:
            token = response.json()["user"]["token"]
            self.client.headers.update({"Authorization": f"Token {token}"})
        return response

    def login(self, email: str, password: str) -> Response:
        body = {"user": {"email": email, "password": password}}
        with allure.step(f"POST запрос на {self.LOGIN_ENDPOINT} с email и password пользователя."):
            response = self.client.post(self.LOGIN_ENDPOINT, json=body)
        if response.status_code == 200:
            token = response.json()["user"]["token"]
            self.client.headers.update({"Authorization": f"Token {token}"})
        return response

    def get_tags(self):
        with allure.step(f"GET запрос на {self.TAGS_ENDPOINT}."):
            response = self.client.get(self.TAGS_ENDPOINT)
        return response

    def get_current_user(self) -> Response:
        with allure.step(f"GET запрос на {self.CURRENTUSER_ENDPOINT} с токеном в headers."):
            response = self.client.get(self.CURRENTUSER_ENDPOINT)
        return response

    def create_article(self, title, description, body, tag_list) -> Response:
        body = {
            "article": {
                "body": body,
                "description": description,
                "tagList": tag_list,
                "title": title,
            }
        }
        with allure.step(
            f"POST запрос на {self.ARTICLE_ENDPOINT} с токеном в headers и телом статьи."
        ):
            response = self.client.post(self.ARTICLE_ENDPOINT, json=body)
        return response

    def delete_article(self, slug) -> Response:
        with allure.step(f"DELETE запрос на {self.ARTICLE_ENDPOINT}/{slug} с токеном в headers."):
            response = self.client.delete(f"{self.ARTICLE_ENDPOINT}/{slug}")
        return response

    def del_auth_token(self):
        with allure.step("Убираем токен из заголовков клиента."):
            self.client.headers.pop("Authorization", None)
