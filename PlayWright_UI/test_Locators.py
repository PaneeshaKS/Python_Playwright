import re
import time

import playwright.async_api
from playwright.sync_api import Page, expect
from playwright.sync_api import sync_playwright

"""
def test_playwright(playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.fill('input[name="username"]', 'Admin')
    page.fill('input[name="password"]', 'admin123')
    page.click('button[type="submit"]')
"""


###### CSS Selectors #####
# for CSS ID Selector=  #terms
# for CSS Class Selector = .terms

###### Verify the Login with valid UN/PW ########
def test_coreLocators(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/#")

    page.get_by_label("Username:").fill('rahulshettyacademy') ## The get_by_label will work when the input tag is covered within the label tag or the label tag should have the ID attribute
    page.get_by_label("Password:").fill('learning')
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    #page.get_by_role("checkbox", name = 'terms').check()
    #page.get_by_role("link", name="terms and conditions").click()
    page.get_by_role("button", name ='Sign In').click()

    time.sleep(5)

###### Verify the Login with invalid UN/PW ########

def test_invalid_credential_login(page:Page):
    # Launching browser
    page.goto("https://rahulshettyacademy.com/loginpagePractise/#")
    # Username field
    page.get_by_label("Username:").fill('rahulshettyacademy')
    # Password filed (wrong password)
    page.get_by_label("Password:").fill('learning123')
    # Checking the T & C check box
    page.locator("#terms").check()
    # Click on sign up button
    page.get_by_role("button", name='Sign In').click()

    #Incorrect username / password.
    # verify the message ## adding the assertion
    expect(page.get_by_text(re.compile("Incorrect.*password."))).to_be_visible(timeout=10000)






