
def test_screenshot_capture(custom_page):
    custom_page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    custom_page.locator("//button[normalize-space()='Login']").evaluate("(element) => {element.style.border = '10px solid blue'}")
    custom_page.locator("//button[normalize-space()='Login']").screenshot(path="screenshot/element.png")
    custom_page.wait_for_timeout(3000)