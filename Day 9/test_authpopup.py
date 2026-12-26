from playwright.sync_api import sync_playwright, expect,Playwright, Page
import pytest

#direct - inject userlogin with url



@pytest.mark.skip
def test_authPopup(page: Page):
    page.goto("https://admin:admin@the-internet.herokuapp.com/basic_auth")
    page.wait_for_load_state()
    expect(Page.locator("text=Congratulations")).to_be_visible()
    page.wait_for_timeout(9000)


def test_authPopup(playwright: Playwright):
    browser=playwright.chromium.launch(headless=False)
    context=browser.new_context(http_credentials={"username": "admin" ,"password" : "admin"})  # if working on muiltiple pages u need context

    page=context.new_page()

    page.goto("https://admin:admin@the-internet.herokuapp.com/basic_auth")
    page.wait_for_load_state()
    expect(Page.locator( "text=Congratulations" )).to_be_visible()
    page.wait_for_timeout(9000)