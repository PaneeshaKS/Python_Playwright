from playwright.sync_api import Page, expect, Playwright

def test_ChildWindowHandling(page:Page):
    #Browser
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    ## This block of code expect the popup
    with page.expect_popup() as newPage:
        page.locator(".blinkingText").click()  ## opens new window
        childPage = newPage.value
        text = childPage.locator(".im-para.red").text_content()
        print(text)

        # extrating the mail address from the long paragraph
        words = text.split("at") # [0]the left side(Please email us) at , [1] right side paragraph (mentor@rahulshettyacademy.com with below template to receive response)
        #email = words[1].split(" ")[0] #[0] mentor@rahulshettyacademy.com, [1]with below template to receive response
        email = words[1].strip().split(" ")[0] ## If we want to remove spaces at begining and ending of the word using strip()
        print(email)

        assert email == "mentor@rahulshettyacademy.com"




