from playwright.sync_api import expect


def test_tabs_and_popups(custom_page):
    """
    custom_page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")

    with custom_page.expect_popup() as p:

        custom_page.locator("//div[@class = 'widget-content']/child::button[@onclick = 'myFunction()']").click()

        custom_page.wait_for_timeout(2000)
    """

    custom_page.goto("https://demo.automationtesting.in/Windows.html")

    with custom_page.expect_popup() as popup_info:
        custom_page.locator('//*[@id="Tabbed"]/a/button').click()
        custom_page.wait_for_timeout(2000)

    new_page = popup_info.value
    new_page.wait_for_timeout(2000)
    title = new_page.title()
    print(title)
    expect(new_page).to_have_title("Selenium")

