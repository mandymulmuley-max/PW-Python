import pytest

from playwright.sync_api import Page, expect

def test_checkbox(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    # select sepcific checbox
    sunday_checkbox=page.get_by_label("Sunday")
    sunday_checkbox.check()
    expect(sunday_checkbox).to_be_checked()
    page.wait_for_timeout(6000)

    days = ['sunday','monday','tuesday','wednesday','thursday','friday','saturday']
    checkboxes=[]

    #for day in days:
        #checkbox=page.get_by_label(day)
        #checkboxes.append(checkbox)
    ## OR ##
    checkboxes=[page.get_by_label(day) for day in days]
    print("total number of checkboxes: ",len(checkboxes))

    # select all cehckboxes each

    for checkbox in checkboxes:
        checkbox.check()
        expect(checkbox).to_be_checked()

        page.wait_for_timeout(6000)

        #check last 3 checkboxes
        for checkbox in checkboxes:
            checkbox.check()
            expect(checkbox).not_to_be_checked()

        #toggle checkboxes
        for checkbox in checkboxes:
            if checkbox.uncheck():
               expect(checkbox).not_to_be_checked()
            else:
                checkbox.check()
                expect(checkbox).to_be_checked()

        page.wait_for_timeout(6000)

        







