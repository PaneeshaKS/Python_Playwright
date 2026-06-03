


def test_simpletest(custom_page):
    custom_page.goto("https://www.carwale.com/")
    expected_title = custom_page.title()
    print(expected_title)
    assert expected_title == "New Cars, Used Cars, Buy a Car, Sell Your Car - CarWale"
    custom_page.wait_for_timeout(2000)

    ##### Browser Navigations

    custom_page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    custom_page.wait_for_timeout(2000)
    custom_page.go_back()  ### Go back navigation
    custom_page.wait_for_timeout(2000)
    custom_page.go_forward()
    custom_page.wait_for_timeout(2000)
    custom_page.reload()
    custom_page.wait_for_timeout(2000)
