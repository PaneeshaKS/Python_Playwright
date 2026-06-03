import random


### Checking the check-box
def test_checkbox_handling(custom_page):

    custom_page.goto("https://testautomationpractice.blogspot.com/")
    # checkboxes = custom_page.locator("//input[@type='checkbox']")
    # checkboxes_count = checkboxes.count()
    # print(f"Checkboxes count: {checkboxes_count}")

    block = custom_page.locator("//label[@for='days']/parent::div")
    checkbox = block.locator("//input[@type='checkbox']")
    check_count = checkbox.count()
    print(f"Total number of checkboxes  = {check_count} ")

    for i in checkbox.all():
        i.click()
        days = i.inner_text()
        id = i.get_attribute("id")
        print(f"Checkboxes : {days} --- {id}")

    custom_page.wait_for_timeout(5000)



### Un-checking the checkbox and checking again
def test_checkbox_assign(custom_page):
    custom_page.goto("https://practice.expandtesting.com/checkboxes")
    block = custom_page.locator("//div[@id = 'menuleft']/following-sibling::div[@id = 'core']")
    checkbox = block.locator("//input[@type='checkbox']")


    for check in checkbox.all():
        check.uncheck()
        check.click()

    custom_page.wait_for_timeout(5000)



### checking random checkbox

def test_random_checkbox(custom_page):
    custom_page.goto("https://testautomationpractice.blogspot.com/")
    block = custom_page.locator("//label[@for='days']/parent::div")

    ## selecting all the checkboxes
    checkbox = block.locator("//input[@type='checkbox']").all()

    ## selecting the random check-box for any one check box
    random_check = random.choice(checkbox)
    random_check.click()
    ## Selecting any 2 or 3 random checkbox
    random_three = random.sample(checkbox,3)

    for check in random_three:
        check.click()


    custom_page.wait_for_timeout(5000)

