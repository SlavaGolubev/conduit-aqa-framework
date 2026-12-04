import allure
from httpx import Client, Response

from utils.config import settings

"""
{
    "user": {
        "id": 97199,
        "email": "jorik@mail.ru",
        "username": "jora2000",
        "bio": null,
        "image": "https://conduit-api.bondaracademy.com/images/smiley-cyrus.jpeg",
        "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyIjp7ImlkIjo5NzE5OX0sImlhdCI6MTc5NTk1NTE5NSwiZXhwIjoxODAxMTM5MTk1fQ.lmc4zQRmrl-msjlI6MUm1SRjm1XIpG0xQ-IFLQdtXJM"
    }
}

{
    "user": {
        "email": "jorik@mail.ru",
        "username": "jora2000",
        "bio": null,
        "image": "https://conduit-api.bondaracademy.com/images/smiley-cyrus.jpeg",
        "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyIjp7ImlkIjo5NzE5OX0sImlhdCI6MTc5NTk1NTI3OSwiZXhwIjoxODAxMTM5Mjc5fQ.MYe14Xb_Go0cqj8ZdTG0ZXuKHb-snCMkLyoGsPQ_OA8"
    }
}

{
    "tags": [
        "Test",
        "Git",
        "Blog",
        "YouTube",
        "Coding",
        "Value-Focused",
        "Bondar Academy",
        "GitHub",
        "Slack",
        "Zoom"
    ]
}

{
    "article": {
        "slug": "TEst-97199",
        "title": "TEst",
        "description": "rhgbdg",
        "body": "Zwhrez",
        "tagList": [
            "xntnfxhm"
        ],
        "createdAt": "2026-11-29T13:12:27.368Z",
        "updatedAt": "2026-11-29T13:12:27.368Z",
        "favorited": false,
        "favoritesCount": 0,
        "author": {
            "username": "jora2000",
            "bio": null,
            "image": "https://conduit-api.bondaracademy.com/images/smiley-cyrus.jpeg",
            "following": false
        }
    }
}
"""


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
