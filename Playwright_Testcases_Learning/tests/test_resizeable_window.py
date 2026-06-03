


def test_window_resize(custom_page):
    custom_page.goto("https://demo.automationtesting.in/Resizable.html")
    resize = custom_page.locator("//div[@class='ui-resizable-handle ui-resizable-se ui-icon ui-icon-gripsmall-diagonal-se']")
    bounding_box = resize.bounding_box()

    start_x = bounding_box["x"] + bounding_box["width"] /2
    start_y = bounding_box["y"] + bounding_box["height"] /2

    custom_page.mouse.move(start_x, start_y)

    custom_page.mouse.down()

    custom_page.mouse.move(start_x+400, start_y + 100)

    custom_page.mouse.up()

    custom_page.wait_for_timeout(5000)
