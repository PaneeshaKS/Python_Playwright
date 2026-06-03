

def test_shadow_root_element(custom_page):
    custom_page.goto("chrome://downloads/")
    custom_page.locator("#searchInput").fill("SearchShadowRoot")

    custom_page.wait_for_timeout(3000)