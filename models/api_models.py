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
