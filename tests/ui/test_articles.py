from playwright.sync_api import expect

from models.api_models import ArticleResponse, RegistrationResponse
from pages.article_page import ArticlePage
from pages.base_page import BasePage
from utils.data_generator import generate_user


def test_article(page, conduit_client):
    test_user = generate_user()
    register_response = conduit_client.register_user(
        email=test_user.email, username=test_user.username, password=test_user.password
    )
    validated_reg_response = RegistrationResponse(**register_response.json())
    token = validated_reg_response.user.token
    art_response = conduit_client.create_article(
        title="Test title",
        description="Test description",
        body="Test body",
        tag_list=["tag1", "tag2"],
    )
    validated_art_response = ArticleResponse(**art_response.json())
    slug = validated_art_response.article.slug
    try:
        main_page = BasePage(page)
        main_page.open()
        main_page.page.evaluate(f"localStorage.setItem('jwtToken', '{token}')")
        article_page = ArticlePage(page, slug)
        article_page.open()
        expect(article_page.title_locator).to_have_text("Test title")
    finally:
        conduit_client.delete_article(slug)
