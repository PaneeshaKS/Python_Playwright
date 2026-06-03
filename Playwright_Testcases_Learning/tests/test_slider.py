

def test_slider(custom_page):
    custom_page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")
    slider = custom_page.locator("//div[@id='HTML7']//span[1]")
    bounding_box = slider.bounding_box()
    start_x = bounding_box["x"] + bounding_box["width"]/2
    start_y = bounding_box["y"] + bounding_box["height"] / 2

    custom_page.wait_for_timeout(5000)

    custom_page.mouse.move(start_x, start_y)

    custom_page.mouse.down()

    custom_page.mouse.move(start_x + 100, start_y)

    custom_page.mouse.up()

    custom_page.wait_for_timeout(5000)


