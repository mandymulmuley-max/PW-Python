from playwright.sync_api import sync_playwright,expect,Page

def test_keyboardactions(page: Page):
     page.goto("https://testautomationpractice.blogspot.com/")

     input1=page.locator("#input1")

     #focus on input 1
     input1.focus()

     page.keyboard.insert_text("Hello team")

     page.keyboard.press("Control+A")

     page.keyboard.press("Control+C")

     #press tab key 2times to navigate or focus on input 2

     page.keyboard.press("Tab")
     page.keyboard.press("Tab")

     page.keyboard.press("Control+V")

     page.keyboard.press("Tab")
     page.keyboard.press("Tab")

     # ctl v - paste the text inside the 3rd i/p box
     page.keyboard.press("Control+V")

     input2=page.locator("#input2")
     input3=page.locator("#input3")

     expect(input2).to_have_value(" Hello team")
     expect(input3).to_have_value(" Hello team")

     page.wait_for_timeout(6000)


