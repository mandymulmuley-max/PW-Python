import pytest
from playwright.sync_api import sync_playwright, expect, Page

def test_frames(page: Page):
    page.goto("https://ui.vision/demo/webtest/frames/")

    frames=page.frames
    print("Number of frames on a page: ", len(frames))

    #frame1
    frame1= page.frame_locator("frame[src='frame_1.html']")  #option 1 frame using css
    inputbox=frame1.locator("input[name='mytext1']")
    inputbox.fill("welcome to hell")

    expect(inputbox).to_have_value("welcome to hell")

    page.wait_for_timeout(5000)