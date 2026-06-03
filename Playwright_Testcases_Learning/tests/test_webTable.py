

def test_web_table(custom_page):
    custom_page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")
    dynamic_table = custom_page.locator("//table[@id = 'taskTable']")

    row_count = dynamic_table.locator("//tbody[@id = 'rows']/tr").count()
    print(f"Row count: {row_count}")


    column_count = dynamic_table.locator("//tr[@id = 'headers']/th").count()
    print(f"Column count: {column_count}")


    get_all_innertext = dynamic_table.locator("//tbody[@id = 'rows']/tr").all_inner_texts()
    #print(f"Get all innertext: {get_all_innertext}")

    for table in get_all_innertext:
        """
        print(table)
        if  "Chrome" in table:
            print(table)
        """
        row = table.strip()
        if "Chrome" in row:
            column = row.split()
            print(column)