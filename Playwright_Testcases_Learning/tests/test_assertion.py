from playwright.sync_api import expect


def test_assertion(custom_page):
    custom_page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")

    ## To check the Current url
    expect(custom_page).to_have_url("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")
    print("All tests passed")

    expect(custom_page).not_to_have_url("Error")
    print('No error message')

    ## To check the title of the page
    expect(custom_page).to_have_title("Automation Testing Practice: PlaywrightPractice")
    print('Title matched ')

    ## To check that particular elemement
    element = custom_page.locator("//button[@name='start' and @class='start']")
    expect(element).to_contain_text("START")

    ## To check specific element

    ele = custom_page.locator("//section[@id = 'role-locators']")
    check = ele.locator("//input[@role='checkbox']")

    expect(check).to_be_visible()
    print('Element matched and its visible ')

    ## To check the cehck box is checked or not
    check.click()
    expect(check).to_be_checked()
    print('Element checked and its visible ')