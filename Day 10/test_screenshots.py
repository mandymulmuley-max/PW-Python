from playwright.sync_api import sync_playwright, expect, Page
import time
import datetime


def test_screenshots_demo(page: Page):
    page.goto("https://demowebshop.tricentis.com/")

    #timestamp=int(time.time()) only for time
    timestamp=datetime.datetime.now().strftime("%Y%m%d%H%M%S")

    #page screenshot (partially/visible)
    page.screenshot(path=f"screenshots/homepage_{timestamp}.png")

    #Full page screenshot
    #page.screenshot(path=f"screenshots/homepage_{timestamp}.png",full_page=True)

    #element spciifc section of page ss

    logo=page.locator("img[alt='Tricentis Demo Web Shop']")
    logo.screenshot(path=f"screenshots/logo_{timestamp}.png")

    # secific section ss

    feautredproducts=page.locator("product-grid.home-page-product.grid")
    feautredproducts.screenshot(path=f"screenshots/feautredproducts_{timestamp}.png")