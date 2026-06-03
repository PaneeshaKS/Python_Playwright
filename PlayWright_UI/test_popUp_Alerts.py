import time

from playwright.sync_api import Playwright, expect, Page

def test_handling_popup(page:Page):
    page.goto("https://selectorshub.com/xpath-practice-page/")
    # def handle_dialog(dialog):
    #         print(f"Dialog message: {dialog.message}")
    #         dialog.accept("Playwright input")  # You can pass input for prompt here
    page.on("dialog", lambda dialog: dialog.accept("Entering values in the prompeted window"))
    page.get_by_role("button", name='Click To Open Window Prompt Alert').click()

def test_handling_alerts(page:Page):
    page.goto("https://selectorshub.com/xpath-practice-page/")
    ### Before we click on the alert button we should write some piece of code to handle the alert box
    # lamda keyword is used to handle the ananomous function (which doesn't have name)
    # #def handle_dialog(dialog):
    #         print(f"Dialog message: {dialog.message}")
    #         dialog.accept()
    #         page.on("dialog", handle_alert)

    ## To accept the alert
    #page.on("dialog",lambda dialog:dialog.accept())
    ## To cancel the alert
    page.on("dialog", lambda dialog: dialog.dismiss())
    page.get_by_role("button", name='Click To Open Window Alert').click()


