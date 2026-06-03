import time

from playwright.sync_api import Playwright, Page, expect

"""
def test_moreValidations(page:Page):
    page.goto("https://selectorshub.com/xpath-practice-page/")
    ## Trying to get the web element by using the placeholder
    email = page.get_by_placeholder("Enter email")
    email.click()
    email.fill("abcd@gmail.com")
    ##
    pwd = page.get_by_placeholder("Enter Password")
    pwd.click()
    pwd.fill("abcd@123")

    company = page.get_by_placeholder("Enter your company").nth(0)
    company.click()
    company.fill("AbcdCbomany")

    cell = page.get_by_placeholder("Enter your mobile number").nth(0)
    cell.click()
    cell.fill("9977886655")

    country = page.locator("//label[normalize-space()='Country']")
    country.click()
    country.fill("India")

    page.get_by_role("Button", name = "Submit").click()

"""

def test_moreValidations2(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_visible()
    page.get_by_role("button", name="Hide").click()
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_hidden()

    time.sleep(3)