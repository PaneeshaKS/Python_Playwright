

def test_alert(custom_page):

    def dialog_handler(dialog):
        dialog.accept("Entering values in the prompeted window")
        custom_page.wait_for_timeout(2000)
        print(dialog.message)
    custom_page.on("dialog",dialog_handler)

    custom_page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")

    ### Simple alert only OK
    custom_page.locator("//button[@id = 'alertBtn']").click()


    ### Confirmation alert Ok and Cancel
    custom_page.locator("//*[@id='confirmBtn']").click()


    #### Prompt allert button
    custom_page.locator("//button[@id='promptBtn']").click()

    custom_page.wait_for_timeout(2000)
