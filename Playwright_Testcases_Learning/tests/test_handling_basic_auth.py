from idlelib.query import CustomRun

import playwright
from playwright.sync_api import sync_playwright, Browser, Page


def test_basic_auth():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(
        http_credentials={"username": "admin", "password": "admin"}
        )
        page = context.new_page()
        page.goto("https://the-internet.herokuapp.com/basic_auth", wait_until="domcontentloaded")
        page.wait_for_timeout(4000)
