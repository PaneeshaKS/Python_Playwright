import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="function")
def custom_browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        yield browser
        browser.close()

@pytest.fixture(scope="function")
def custom_page(custom_browser):
    context = custom_browser.new_context()
    page = context.new_page()
    yield page
    page.close()
