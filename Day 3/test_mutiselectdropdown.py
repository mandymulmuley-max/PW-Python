import pytest
from playwright.sync_api import Page, expect


def test_multi_select_dropdown(page: Page):
     page.goto("https://testautomationpractice.blogspot.com/")

     #select muti options from D.D
     page.locator("#colors").select_option(label=["Red", "White", "Green"]) #by label

     page.wait_for_timeout(6000)
