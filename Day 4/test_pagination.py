# row .inner_test() -prints entire data of that particular row
#handling pagination how to check multiple pages 1,2,3,--6
from playwright.sync_api import expect, Page

def test_pagination_table(page:Page):
    page.goto("https://datatables.net/examples/basic_init/zero_configuration.html")

    has_more_pages=True

    while has_more_pages:
        rows=page.locator('#example tbody tr').all()
        for row in rows:
            print(row.inner_text())
        page.wait_for_timeout(7000)

        next_button=page.locator("button[aria-lable=Next']")
        is_disabled=next_button.get_attribute("class")

        if "disabled" in is_disabled:
            has_more_pages=False
        else:
            next_button.click()