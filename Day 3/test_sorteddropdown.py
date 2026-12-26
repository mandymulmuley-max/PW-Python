import pytest
from playwright.sync_api import Page, expect


def test_multi_select_dropdown(page: Page):
     page.goto("https://testautomationpractice.blogspot.com/")

     dropdown_options=page.locator("#animals>option") #sorted
     #dropdown_options=page.locator("#colors>option") #unsorted

     options_text=[text.strip() for text in dropdown_options.all_text_contents() ]

     orignal_list=options_text.copy()
     sorted_list=sorted(options_text)

     print("orignal_list:",orignal_list)
     print("sorted_list:",sorted_list)

     if orignal_list==sorted_list:
         print("dropdown options are in sorted order....")
         #assert True
     else:
         print("dropdown options are in Not sorted order....")
         #assert False

     page.wait_for_timeout(6000)





