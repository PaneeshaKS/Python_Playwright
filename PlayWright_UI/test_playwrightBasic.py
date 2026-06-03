from playwright.sync_api import Page

"""
## Approach -1
def test_playwright_basic(playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context() ## executing this in the incognito mode
    page = context.new_page()
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
"""
## Approach -2
## Chromium, headless mode, single context
def test_playwright_shortcut(page:Page):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php")
