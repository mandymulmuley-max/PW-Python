import pytest
from playwright.sync_api import Page, expect
def test_single_select_dropdown(page: Page):
     page.goto("https://testautomationpractice.blogspot.com/")

     #3 ways to select option from dropdown
     #page.locator("#country").select_option(label="India"
     #page.locator("#country").select_option(index=4) # by index starts from 0
     # cehck no of options in D.D
     dropdown_options = page.locator("#country>option")
     expect(dropdown_options).to_have_count(10)
     options_text=[text.strip() for text in dropdown_options.all_text_contents()]
     print(options_text)


     page.wait_for_timeout(6000)
