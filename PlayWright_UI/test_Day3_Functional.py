import time

from playwright.sync_api import sync_playwright, Playwright, expect, Page

## Validated Iphone and Nokia mobile by adding into cart
def test_UIValidationScript(page:Page):
    #Browser
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    #Username
    page.get_by_label("Username:").fill('rahulshettyacademy')
    #Password
    page.get_by_label("Password:").fill('learning')
    #Dropdown  
    page.get_by_role("combobox").select_option("teach")
    #Check box
    page.get_by_role("checkbox", name='terms').check()
    #Sing Up clicks
    page.get_by_role("button", name='Sign In').click()
    # Finding the Iphone product element
    Iphone = page.locator("app-card").filter(has_text="iphone X")
    Iphone.get_by_role("button").click()
    #finding the Nokia product element
    Nokia = page.locator("app-card").filter(has_text="Nokia Edge")
    Nokia.get_by_role("button").click()
    #click on checkout
    page.get_by_text("Checkout").click()
    
    ## verifying the product in cart ## to_have count is used to validate the number of item added to the cart
    expect(page.locator(".media-body")).to_have_count(2)

    time.sleep(3)



