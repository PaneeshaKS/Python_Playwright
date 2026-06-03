


def test_link(custom_page):
    custom_page.goto("https://www.wikipedia.org/")
    links = custom_page.locator("a").all()

    print(f"Length of links: {len(links)}")

    for link in links:
        text = link.inner_text()
        get_link = link.get_attribute("href")

        print(f"The text of the link is {text} ------ {get_link}")



    #### Print only specific

    spec_panels = custom_page.locator("//nav[@aria-label='Other projects']")
    block = spec_panels.locator("a").all()
    print(f"Length of spec panel: {len(block)}")

    for spec_panel in block:
        text = spec_panel.inner_text()
        linkss = spec_panel.get_attribute("href")
        print(f"The text of the links is {text} ------ {linkss}")

