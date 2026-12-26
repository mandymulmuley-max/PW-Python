import time

from playwright.sync_api import sync_playwright


def test_search_product():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://www.automationpractice.pl/index.php", wait_until="domcontentloaded")
        page.wait_for_load_state("networkidle")

        search_box = page.locator("input[name='search_query123']")
        search_box.fill("T-shirts")
        page.locator("button[name='submit_search']").click()
        time.sleep(2)

        product = page.locator("text=Faded Short Sleeve T-shirts")
        assert product.is_visible()
        browser.close()
