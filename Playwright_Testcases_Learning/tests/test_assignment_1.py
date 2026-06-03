
def test_assignment_1(custom_page):
    # custom_page.goto("https://www.google.com/")
    # custom_page.locator("//textarea[@id='APjFqb']").fill("capgemini")
    # custom_page.locator("//div[@class='lJ9FBc']//input[@name='btnK']").click()
    #
    # links = custom_page.locator("a").all()
    # print(f"Length of links: {len(links)}")
    #
    # for i in links:
    #     text = i.inner_text()
    #     link = i.get_attribute("href")
    #     print(f"Link: {link}  ---- {text}")
    custom_page.goto("https://www.makemytrip.com/flights/")
    custom_page.locator("//input[@id='fromCity']").click()



    custom_page.wait_for_timeout(5000)