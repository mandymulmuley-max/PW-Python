from playwright.sync_api import Page, expect

def test_verifyPageUrl(page:Page):
    page.goto("https://www.automationpractice.pl/")
    expect(page).to_have_url("https://www.automationpractice.pl/")
