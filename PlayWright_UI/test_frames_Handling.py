# from playwright.sync_api import Page, expect, Playwright
#
# def test_handling_frames(page:Page):
#     page.goto("https://rahulshettyacademy.com/AutomationPractice/")
#
#     pageframe = page.frame_locator("#courses - iframe")
#     pageframe.get_by_role("link", name="All Access plan").click()
#     expect(pageframe.locator("body")).to_contain_text("Happy Subscibers!")
import time

from playwright.sync_api import Page, expect

# def test_handling_frames(page: Page):
#     page.goto("https://rahulshettyacademy.com/AutomationPractice/")
#
#     # Correct iframe selector
#     pageframe = page.frame_locator("#courses-iframe")
#
#     # Click the link inside the iframe
#     pageframe.get_by_role("link", name="All Access plan").click()
#
#     # Optional assertion
#     #expect(pageframe.locator("body")).to_contain_text("Happy Subscribers")
#     body = pageframe.locator("body")
#     print(body)


