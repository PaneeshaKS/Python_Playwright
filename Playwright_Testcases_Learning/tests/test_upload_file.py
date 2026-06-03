

""""
### Uploading single file
def test_upload_file(custom_page):
    custom_page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")
    custom_page.locator("//input[@id='singleFileInput']").set_input_files("C:\\Users\\paneek\\Downloads\\dummy.txt")
    custom_page.wait_for_timeout(3000)

"""
### Uploading multiple file

def test_upload_file(custom_page):
    custom_page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")
    custom_page.locator("//input[@id='multipleFilesInput']").set_input_files(
        "C:\\Users\\paneek\\Downloads\\dummy.txt",
        "C:\\Users\\paneek\\Downloads\\dummy.txt",
        "C:\\Users\\paneek\\Downloads\\dummy.txt",
        "C:\\Users\\paneek\\Downloads\\dummy.txt",
    )