from datetime import datetime

from pydantic import BaseModel, EmailStr


class UserAfterLogin(BaseModel):
    email: EmailStr
    username: str
    bio: str | None
    image: str
    token: str


class UserAfterRegistration(BaseModel):
    id: int
    email: EmailStr
    username: str
    bio: str | None
    image: str
    token: str


class RegistrationResponse(BaseModel):
    user: UserAfterRegistration


class LoginResponse(BaseModel):
    user: UserAfterLogin


class TagsResponse(BaseModel):
    tags: list[str]


"""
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
}"""


class Author(BaseModel):
    username: str
    bio: str | None
    image: str
    following: bool


class Article(BaseModel):
    slug: str
    title: str
    description: str
    body: str
    tagList: list[str]
    createdAt: datetime
    updatedAt: datetime
    favorited: bool
    favoritesCount: int
    author: Author


class ArticleResponse(BaseModel):
    article: Article
