import time

from playwright.sync_api import Page, expect, Playwright

def test_mouse_hover(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")
    page.locator(".dropbtn").hover()
    page.get_by_role("link", name = "Mobiles").click()
    time.sleep(5)