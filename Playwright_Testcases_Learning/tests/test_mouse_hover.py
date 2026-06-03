from playwright.sync_api import expect


def test_mouse_hover(custom_page):
    # custom_page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")
    # custom_page.locator("//button[@class ='dropbtn']").hover()
    # custom_page.get_by_role("link", name="Mobiles").click()
    # custom_page.wait_for_timeout(3000)

    custom_page.goto("https://www.way2automation.com/")
    custom_page.locator("//*[@id='menu-item-27580']/a/span[2]").hover()
    custom_page.wait_for_timeout(2000)
    custom_page.locator("//*[@id='menu-item-27585']").hover()
    custom_page.wait_for_timeout(2000)
    custom_page.locator("//*[@id='menu-item-27587']/a/span[2]").click()
    custom_page.wait_for_timeout(2000)
    #custom_page.locator("//*[@id='menu-item-27592']/a/span[2]").click()



