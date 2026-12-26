import pytest
from playwright.sync_api import expect, Playwright,Page #witout creating looping statemnets we can create statements multiple times-data driven testing

search_items=['laptop', 'Gift card', 'smartphone', 'monitor'] #paramtrize this data

@pytest.mark.parametrize("item", search_items)
def test_search_item(item,page:Page):
    page.goto("https://demo webshop.tricentis.com/")

    page.locator("#small-searchterms").fill(item)
    page.locator("input[value='Search']").click()

    #assertion
    first_result=page.locator("h2 a").nth(0)  #returns 1st item
    expect(first_result).to_contain_text("laptop",ignore_case=True)







