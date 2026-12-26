#handling dialogues
import pytest
from playwright.sync_api import sync_playwright, expect, Page

@pytest.mark.skip
def test_simple_dialog(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    #approach 1
    #registering event
    def handle_dialog(dialog):
        dialog.accept()
    page.on("dailog",handle_dialog)
    page.locator("#alertBtn").click()
    page.wait_for_timeout(6000)

def test_simple_dialog2(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    #approach 2
    page.on("dailog",lambda dialog:dialog.accept())
    page.wait_for_timeout(3000)
    page.locator("#alertBtn").click() #clicikng on button which open dialog box
    page.wait_for_timeout(6000)
