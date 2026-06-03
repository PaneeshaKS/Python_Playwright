
"""
def test_drag_and_drop(custom_page):
    custom_page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")

    source = custom_page.locator("//p[normalize-space()='Drag me to my target']")
    target = custom_page.locator("//div[@id='droppable']")

    ### approach-1
    #source.drag_to(target)

    ## Approach -2

    source_box = source.bounding_box()
    target_box = target.bounding_box()

    custom_page.mouse.move(
        source_box["x"] + source_box["width"]/2,
        source_box["y"] + source_box["height"]/2
    )
    custom_page.mouse.down()

    custom_page.mouse.move(
        target_box["x"] + target_box["width"]/2,
        target_box["y"] + target_box["height"]/2
    )
    custom_page.mouse.up()

    custom_page.wait_for_timeout(5000)
"""

#### Assignment

def test_dragdrop_ass(custom_page):
    custom_page.goto("https://demo.automationtesting.in/Static.html")


    source = [custom_page.locator("//img[@id='angular']"),custom_page.locator("// img[ @ id = 'node']"),custom_page.locator("// img[ @ id = 'mongo']")]
    target = custom_page.locator("//div[@id='droparea']")

    for drag in source:
        drag.drag_to(target)

    custom_page.wait_for_timeout(5000)
