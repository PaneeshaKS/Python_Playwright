

### Xpath don't support the Shadow dom element
def test_shadow_dom(custom_page):
    custom_page.goto("https://books-pwakit.appspot.com/")
    ## Using the CSS Selector
    #custom_page.locator("#input").fill("Abcdefghi")

    ## Using get_by_role
    #custom_page.locator("book-app").get_by_role("searchbox",name="Search Books").fill("Welcome")

    custom_page.get_by_role("searchbox", name="Search Books").fill("Welcome")