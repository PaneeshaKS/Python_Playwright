from playwright.sync_api import Page, expect, Playwright
"""
def test_tabel(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")

    ## Check the price of the Master In Selenium == 3000 in a table
    count_header = page.locator("//table[@name='BookTable']//th")
    for i in range(count_header.count()):
        if count_header.nth(i).filter(has_text="Price").count()>0:
            pricecolValue = i
            print("Index value of Price : ",pricecolValue)
            break
    row = page.locator("//table[@name='BookTable']//tr").filter(has_text="Master In Selenium")
    expect(row.locator("//table[@name='BookTable']//td").nth(pricecolValue)).to_have_text("3000")

"""
from playwright.sync_api import Page, expect

def test_tabel(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")

    # Find the index of the "Price" column
    headers = page.locator("//table[@name='BookTable']//th")
    price_col_index = None
    for i in range(headers.count()):
        if headers.nth(i).inner_text().strip() == "Price":
            price_col_index = i
            print("Index value of Price:", price_col_index)
            break

    # Ensure we found the column
    assert price_col_index is not None, "Price column not found"

    # Find the row containing "Master In Selenium"
    rows = page.locator("//table[@name='BookTable']//tr")
    for i in range(rows.count()):
        row = rows.nth(i)
        if "Master In Selenium" in row.inner_text():
            cells = row.locator("td")
            expect(cells.nth(price_col_index)).to_have_text("3000")
            break