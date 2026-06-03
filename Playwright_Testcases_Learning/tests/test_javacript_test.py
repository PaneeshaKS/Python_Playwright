


def test_javascript(custom_page):
    custom_page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    custom_page.locator('//*[@id="app"]/div[1]/div/div[1]/div/div[2]/div[2]/form/div[3]/button').evaluate("(element) => {element.style.border = '5px solid red'}")
    custom_page.wait_for_timeout(3000)