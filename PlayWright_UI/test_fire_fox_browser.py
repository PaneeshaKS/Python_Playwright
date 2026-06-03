import time

from playwright.sync_api import Playwright, expect
from playwright.sync_api import sync_playwright, Page


def test_fire_fox_browser(playwright:Playwright):
    browser = playwright.firefox.launch(headless=False)
    page = browser.new_page()

    page.goto("https://rahulshettyacademy.com/loginpagePractise/#")

    page.get_by_label("Username:").fill(
        'rahulshettyacademy')  ## The get_by_label will work when the input tag is covered within the label tag or the label tag should have the ID attribute
    page.get_by_label("Password:").fill('learning')
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    # page.get_by_role("checkbox", name = 'terms').check()
    # page.get_by_role("link", name="terms and conditions").click()
    page.get_by_role("button", name='Sign In').click()

    time.sleep(5)