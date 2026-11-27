
from playwright.sync_api import Page
import pytest


@pytest.fixture
def page_seznam(page: Page):
    page.goto("https://www.seznam.cz/")
    yield page


def test_title(page_seznam):
    assert "Seznam" in page_seznam.title()


def test_email_login(page_seznam):
    login = page_seznam.get_by_role("link", name="Přihlásit", exact=True)
    assert login.is_visible()


def test_maps_link(page_seznam):
    maps = page_seznam.get_by_role("link", name="Mapy", exact=True)
    assert maps.is_visible()
    assert "mapy.com" in maps.get_attribute("href")
