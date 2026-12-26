#test- create booking(POST request with static body)
#request type- POST


from playwright.sync_api import Playwright


def test_create_booking(playwright:Playwright):
    base_url = "https://restful-booker.herokuapp.com"
    # how to create request context
    request_context=playwright.request.new_context()

    request_body= {
    "firstname": "Jane",
    "lastname": "Doe",
    "totalprice": 111,
    "depositpaid": True,
    "bookingdates": {
        "checkin": "2018-01-01",
        "checkout": "2019-01-01"
    },
    "additionalneeds": "Extra pillows please"
}
    response=request_context.post(f"{base_url}/booking",data=request_body)


    #validatiom
    assert response.ok
    assert response.status==200

    response_body=response.json
    print("Response body=====>",response_body)

    assert "bookingid" in response_body
    assert "booking" in response_body

    #data validation
    booking=response_body ["booking"]

    assert booking["firstname"] == "Jane"
    assert booking["lastname"] == "Doe"
    assert booking["totalprice"] == 111
    assert booking["depositpaid"] is True
    assert booking["additionalneeds"] == "Extra pillows please"

    #nested
    assert booking["bookingdates"]["checkin"] == "2018-01-01"
    assert booking["bookingdates"]["checkout"] == "2019-01-01"

    #close api context

    request_context.dispose()



