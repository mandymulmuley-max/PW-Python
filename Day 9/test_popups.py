from playwright.sync_api import sync_playwright, expect, Playwright

def test_handle_popups(playwright: Playwright):
    browser=playwright.chromium.launch(headless=False)
    context=browser.new_context()
    page=context.new_page()

    page.goto("https://testautomationpractice.blogspot.com/")

    #def handle_popup(popup):
        #popup.wait_for_state()

    #page.on("popup",handle_popup)

    page.on("popup",lambda popup: popup.wait_for_load_state())
    page.locator("#Popup").click()
    page.wait_for_timeout(5000)

    all_popups=context.pages
    print("Total number of popup/pages:",len(all_popups))