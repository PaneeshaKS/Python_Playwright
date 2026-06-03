

### Basic HTMl and CSS Dropdown

def test_basic_dropdown(custom_page):
    custom_page.goto("https://www.wikipedia.org/")
    select = custom_page.locator("[name = 'language']")
    # option_text = select.locator("option").all_text_contents()

    ######## To get the count of the dropdown
    options = custom_page.locator("option").all()
    print(f"The total number of options is {len(options)}")

    ### To print all the elements

    for option in options:
        text = option.inner_text()
        language = option.get_attribute("lang")
        print(f"The text of the option is {text} ------ {language}")


    #
    # option_test = select.all_text_contents()
    # for index, value in enumerate(option_test):
    #     print(f"{index}: {value}")

    # # custom_page.select_option('select',value='te') ## Index, text,
    # custom_page.select_option('select', index = 4)
    # custom_page.wait_for_timeout(2000)
