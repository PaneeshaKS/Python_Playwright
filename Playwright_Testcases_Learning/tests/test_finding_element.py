
### https://playwright.dev/python/docs/locators ####


def test_finding_element(custom_page):
    custom_page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    # custom_page.get_by_placeholder("Username").fill("Admin")
    # custom_page.get_by_placeholder("Password").fill("admin123")
    # custom_page.get_by_role("button",name="").click()

    custom_page.locator("[name = 'username']").fill("Admin")
    custom_page.locator("[name = 'password']").fill("admin123")
    # custom_page.get_by_role("button", name="Login").click()
    # custom_page.locator("button:has-text(' Login ')").click()
    custom_page.locator("button").filter(has_text=' Login ')

    actual_title = custom_page.title()
    assert actual_title == "OrangeHRM"
