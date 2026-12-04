from models.api_models import ArticleResponse, LoginResponse, RegistrationResponse, TagsResponse
from utils.data_generator import generate_user


def test_registration(conduit_client):
    test_user = generate_user()
    response = conduit_client.register_user(
        email=test_user.email, username=test_user.username, password=test_user.password
    )
    valid_response = RegistrationResponse(**response.json())
    assert valid_response.user.username == test_user.username
    assert valid_response.user.email == test_user.email


def test_login(conduit_client):
    test_user = generate_user()
    registration_response = conduit_client.register_user(
        email=test_user.email, username=test_user.username, password=test_user.password
    )
    valid_reg_response = RegistrationResponse(**registration_response.json())
    token = valid_reg_response.user.token

    login_response = conduit_client.login(email=test_user.email, password=test_user.password)
    valid_log_response = LoginResponse(**login_response.json())

    assert valid_log_response.user.username == test_user.username


def test_get_tags(conduit_client):
    response = conduit_client.get_tags()
    TagsResponse(**response.json())


def test_create_article(conduit_client):
    test_user = generate_user()
    conduit_client.register_user(
        username=test_user.username, email=test_user.email, password=test_user.password
    )
    response = conduit_client.create_article(
        body="Test body article",
        title="Test title",
        tag_list=["Test tag"],
        description="Test description",
    )
    valid_art_response = ArticleResponse(**response.json())
    assert valid_art_response.article.title == "Test title"
    assert valid_art_response.article.body == "Test body article"
    assert valid_art_response.article.description == "Test description"
    assert "Test tag" in valid_art_response.article.tagList


def test_delete_article(conduit_client):
    test_user = generate_user()
    conduit_client.register_user(
        username=test_user.username, email=test_user.email, password=test_user.password
    )
    response = conduit_client.create_article(
        body="Test body article",
        title="Test title",
        tag_list=["Test tag"],
        description="Test description",
    )
    valid_art_response = ArticleResponse(**response.json())
    article_slug = valid_art_response.article.slug
    response = conduit_client.delete_article(article_slug)
    assert response.status_code == 204
