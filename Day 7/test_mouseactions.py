import pytest
from playwright.sync_api import sync_playwright, expect, Page

@pytest.mark.skip
def test_mouse_hover(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    pointme=page.locator(".dropbtn")
    pointme.hover()

    laptop=page.locator('.dropdown-content a:nth-child(2)')
    laptop.hover()

    page.wait_for_timeout(6000)

#right click action of mouse
@pytest.mark.skip
def test_mouse_rightclick(page: Page):
    page.goto("http://swisnl.github.io/jQuery-contextMenu/demo.html")
    button=page.locator(".context-menu-one")
    button.click(button="right") # performs , left, mouse action

    page.wait_for_timeout(6000)

# double click
@pytest.mark.skip
def test_mouse_doubleclick(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    btncopy=page.locator("button[ondblclick='myFunction1()']")
    btncopy.dblclick()   #double click mouse action
    field2=page.locator("#field2")
    expect(field2).to_have_value("Hello")

    page.wait_for_timeout(6000)


#drag and drop using mouse actions
def test_draganddrop(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    source=page.locator("#draggable")
    target=page.locator("#droppable")

    #source.hover()
   # page.mouse.down()
    #target.hover()
    #page.mouse.up()

   #approach 2








