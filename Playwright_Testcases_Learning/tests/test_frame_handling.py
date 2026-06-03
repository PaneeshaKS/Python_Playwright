

def test_handling_frames(custom_page):
    custom_page.goto("https://demo.automationtesting.in/Frames.html")
    ## First we have to locate the Iframe tag

    #### Single Iframe
    # frame = custom_page.frame_locator("#singleframe")
    # frame.locator("//input[@type='text']").fill("testing@1234")
    # custom_page.wait_for_timeout(2000)

    ### Nested Frame

    custom_page.locator("//a[normalize-space()='Iframe with in an Iframe']").click()


    mainframe = custom_page.frame_locator("//*[@id='Multiple']/iframe")
    childframe = mainframe.frame_locator("iframe")
    childframe.locator("//input[@type='text']").fill("Testing @ 123")

    custom_page.wait_for_timeout(2000)