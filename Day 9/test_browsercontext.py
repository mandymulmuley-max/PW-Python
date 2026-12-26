from playwright.async_api import Playwright
from playwright.sync_api import sync_playwright, expect, Page

def test_browsercontext(playwright:Playwright): # if want to create ur own broswer start with playwrght not Page
   #chromium=playwright.chromium
   #browser=chromium.launch()

    browser=playwright.chromium.launch(headless=False) #create browser and want to run in hedless mode

    context=browser.new_context()  #create context
    page1=context.new_page()     #create page1
    page2=context.new_page()     #page2

    page1.goto("https://playwright.dev/")
    page1.wait_for_timeout(3000)
    expect(page1).to_have_title("Fast and reliable end-to-end testing for modern web apps | Playwright")

    page2.goto("https://www.selenium.dev/")  #create multiple pages to launch on browser
    page2.wait_for_timeout(3000)
    expect(page2).to_have_title("Selenium")
