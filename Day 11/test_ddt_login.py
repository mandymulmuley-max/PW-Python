#paramatrize the data below

login_test_Data=[ ("MandarMM@1234.com ","Nagpur@123","valid"),
                  ("Ivalid@123.com","abd@123","invalid"),
                  ("","","invalid"),
                ]


import pytest
from playwright.sync_api import expect,Page

@pytest.mark.parametrize("email,password,validity",login_test_Data)
def test_login_data_driven(email,password,validity,page: Page):
    page.goto("https://demowebshop.tricentis.com/login")

    #login form
    page.locator("#Email").fill(email)
    page.locator("#Password").fill(password)
    page.locator("input[value='Log in']").click()


    #validation
    if validity=="valid":
        logout_link=page.locator("a[href='/logout']")
        expect(logout_link).to_be_visible(timeout=5000)
    else:
        error_message=page.locator(".validation-summary-errors")
        expect(error_message).to_be_visible(timeout=5000)

        #assertion for error  msg displayed
        expect(page).to_have_url("https://demowebshop.tricentis.com/login")


