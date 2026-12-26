import time

from playwright.sync_api import Page, expect

def test_example(page: Page):
    page.goto("https://books-pwakit.appspot.com/")
    #page.locator("#input").fill("Welcome") #directly using css selector
    #page.locator('book-app').get_by_role("textbox", name: 'Search Books').fill("Welcome")  #using selector HUB suggestion
    page.get_by_role("searchbox", name='Search Books').fill("Welcome")     #DIRECT
    time.sleep(6)
