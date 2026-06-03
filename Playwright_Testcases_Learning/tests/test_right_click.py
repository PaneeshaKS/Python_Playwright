

def test_right_click(custom_page):
    custom_page.goto("https://practice.expandtesting.com/context-menu")

    # rgt_clc = custom_page.locator("//*[@id='hot-spot']")
    section = custom_page.locator("//div[@class='page-layout']//div[@class='container']")
    rgt_clc = section.locator("#hot-spot")
    rgt_clc.click(button="right")

    #### OR #####
    section.locator("#hot-spot").click(button="right")

    # dialog = custom_page.wait_for_event("dialog")
    # print(f"✅ Alert text: {dialog.message}")
    # dialog.accept()  # Close the alert

    custom_page.wait_for_timeout(5000)