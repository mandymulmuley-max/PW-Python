import pytest                          #J query method code for both past and future date
from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page


def select_date(page,target_year, target_month, target_date, is_future):
    while True: # while loop decide month and year
        current_month=page.locator('.ui-datepicker-month').text_content()
        current_year=page.locator('.ui-datepicker-year').text_content()

        if current_month==target_month and current_year==target_year:
            break
        if is_future==True:
            page.locator(".ui-datepicker-next").click() # for future date
        else:
            page.locator(".ui-datepicker-prev").click() # for past date
    all_dates=page.locator(".ui-datepicker-calendar td").all()

    for dt in all_dates:
        date_text=dt.inner_text()
        if(date_text==target_date):
            dt.click()
            break



def test_jquery_datepicker(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    date_input=page.locator("#datepicker")

    #approach 1
    #date_input.fill("26/06/2026")
    #expect(date_input).to_have_value("26/06/2026")

    #approach 2
    #select_date(page,"2027","October" ,"15")

    is_future= True
    year = "2027"
    month = "October"
    date = "15"

    date_input.click() # opens datepicker
    select_date(page,year,month,date,is_future)
    print("Selected date===>:",date_input.input_value())
    expect(date_input).to_have_value("10/15/2027")


    page.wait_for_timeout(5000)