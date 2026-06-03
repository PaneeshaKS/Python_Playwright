import os.path


def test_file_download(custom_page):
    custom_page.goto("https://the-internet.herokuapp.com/basic_auth")

    with custom_page.expect_download() as download_info:
        custom_page.locator("").click()

    download = download_info.value


    project_dir = os.path.join(os.path.dirname(os.getcwd()), "download")
    os.makedirs(project_dir, exist_ok=True)

    file_path = os.path.join(project_dir, "##Name of the downloading file")

    download.save_as(file_path)

    print(f"File downloaded to {file_path}")
