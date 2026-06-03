import json

from playwright.sync_api import Playwright


def test_crete_booking(playwright:Playwright):

    base_url = "https://restful-booker.herokuapp.com"

    request_context = playwright.request.new_context(base_url=base_url, ignore_https_errors=True)

    ### Load external JSON file
    file =  open("/PlayWright_API/testdata/post_request_body.json", 'r')
    request_body = json.load(file)

    response = request_context.post(base_url + "/booking", data=request_body)

    ### validation

    assert response.ok
    assert response.status == 200

    ## field validation

    response_body = response.json()
    print(response_body)

    assert "bookingid" in response_body
    assert "booking" in response_body

    booking = response_body["booking"]

    assert booking["firstname"] == "Jim"
    assert booking["lastname"] == "Brown"
    assert booking["totalprice"] == 111
    assert booking["depositpaid"] == True

    ## Nested data validation
    assert booking["bookingdates"]["checkin"] == "2018-01-01"
    assert booking["bookingdates"]["checkout"] == "2019-01-01"

    ### Close the API Context
    request_context.dispose()
    
