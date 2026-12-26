from playwright.sync_api import expect, Page

def test_upload_singlefile(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    # uploading single file
    page.locator("#singleFileInput").set_input_files("uploads/Test1.txt")
    page.locator("button:has-text('Upload single File')").click()

    #validation
    expect(page.locator("#singleFileStatus")).to_contain_text("Test1.txt")
    print("File uploaded..")
    page.wait_for_timeout(5000)